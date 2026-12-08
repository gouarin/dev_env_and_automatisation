// Build every deck slides/<name>/slides.md into docs/public/slides/<name>/,
// so that VitePress serves it at <base>slides/<name>/.
import { execFileSync } from 'node:child_process'
import { existsSync, readdirSync } from 'node:fs'
import { join } from 'node:path'

const base = process.env.BASE_URL ?? '/dev_env_and_automatisation'
const decks = readdirSync('slides', { withFileTypes: true })
  .filter((entry) => entry.isDirectory() && existsSync(join('slides', entry.name, 'slides.md')))
  .map((entry) => entry.name)

for (const deck of decks) {
  console.log(`building slides/${deck}`)
  execFileSync(
    'npx',
    ['slidev', 'build', join('slides', deck, 'slides.md'),
      '--base', `${base}/slides/${deck}/`,
      '--out', join('..', '..', 'docs', 'public', 'slides', deck)],
    { stdio: 'inherit' },
  )
}
