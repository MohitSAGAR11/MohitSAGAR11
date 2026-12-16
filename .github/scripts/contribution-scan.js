// Saves the past year's contribution calendar to data/contributions.json, which
// render_cards.py draws the README's contribution cards from.
// Called by .github/workflows/contribution-scan.yml.

const fs = require('fs');

const USER = 'MohitSAGAR11';

const LEVEL = { NONE: 0, FIRST_QUARTILE: 1, SECOND_QUARTILE: 2, THIRD_QUARTILE: 3, FOURTH_QUARTILE: 4 };

const QUERY = `
  query($login: String!) {
    user(login: $login) {
      contributionsCollection {
        contributionCalendar {
          totalContributions
          weeks { contributionDays { date weekday contributionCount contributionLevel } }
        }
      }
    }
  }`;

async function fetchCalendar(github) {
  const { user } = await github.graphql(QUERY, { login: USER });
  return user.contributionsCollection.contributionCalendar;
}

// The calendar as plain data, read by .github/scripts/render_cards.py. Days run oldest
// first; `level` is GitHub's own 0-4 quartile, so the cards shade cells the way GitHub does.
const DATA_FILE = 'data/contributions.json';

function writeData(calendar) {
  const days = calendar.weeks.flatMap((week) => week.contributionDays).map((day) => ({
    date: day.date,
    count: day.contributionCount,
    level: LEVEL[day.contributionLevel] ?? 0,
  }));
  // One day per line keeps the daily commit's diff readable.
  const head = `{"user": ${JSON.stringify(USER)}, "total": ${calendar.totalContributions}, "days": [`;
  const body = days.map((day) => `  ${JSON.stringify(day)}`).join(',\n');
  fs.mkdirSync('data', { recursive: true });
  fs.writeFileSync(DATA_FILE, `${head}\n${body}\n]}\n`);
}

module.exports = async ({ github, core }) => {
  const calendar = await fetchCalendar(github);
  if (!calendar.weeks.length) {
    core.setFailed('Contribution calendar came back empty.');
    return;
  }

  writeData(calendar);
  core.info(`Saved ${calendar.totalContributions} contributions across ${calendar.weeks.length} weeks.`);
};
