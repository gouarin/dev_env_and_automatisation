import { defineConfig } from 'vitepress'

const repo = 'https://github.com/gouarin/dev_env_and_automatisation'

// Same attribution as LICENSE-CONTENT, shown under every page by
// theme/LicenseNotice.vue and exposed in the HTML metadata.
const authors = [{ name: 'Loïc Gouarin', link: 'https://github.com/gouarin' }]

export default defineConfig({
  lang: 'fr-FR',
  title: 'Développement et automatisation',
  description: "Cadre de développement et automatisation pour l'open source",
  base: `${process.env.BASE_URL ?? '/dev_env_and_automatisation'}/`,
  // decks built by Slidev into docs/public/slides/
  ignoreDeadLinks: [/^\/slides\//],
  cleanUrls: true,
  lastUpdated: true,
  head: [['meta', { name: 'author', content: authors.map((a) => a.name).join(', ') }]],

  markdown: {
    // `${{ ... }}` (GitHub Actions) in inline code must not be read as Vue interpolation
    config(md) {
      const codeInline = md.renderer.rules.code_inline!
      md.renderer.rules.code_inline = (...args) => codeInline(...args).replace('<code', '<code v-pre')
    },
    container: {
      infoLabel: 'Note',
      tipLabel: 'Astuce',
      warningLabel: 'Attention',
      dangerLabel: 'Danger',
      detailsLabel: 'Détails',
    },
  },

  themeConfig: {
    // `title` stays in the browser tab; this shorter one fits above the sidebar
    siteTitle: 'Dev & automatisation',
    authors,
    copyrightYear: '2023-2026',
    license: {
      message: 'Ce contenu est publié sous licence',
      linkText: 'CC BY-SA 4.0',
      linkHref: 'https://creativecommons.org/licenses/by-sa/4.0/deed.fr',
    },

    nav: [
      { text: 'Cours', link: '/' },
      {
        text: 'Slides',
        items: [
          { text: 'Jour 1', link: '/slides/jour-1/', target: '_blank' },
          { text: 'Jour 2', link: '/slides/jour-2/', target: '_blank' },
        ],
      },
    ],

    sidebar: [
      { text: 'Présentation', link: '/' },
      {
        text: "Tour d'horizon",
        items: [
          { text: 'Environnement de développement', link: '/overview/environment' },
          { text: 'La communication', link: '/overview/communication' },
          { text: "Faciliter l'ajout de code", link: '/overview/pre-commit' },
          { text: 'Configurer son dépôt GitHub', link: '/overview/depot' },
          { text: 'GitHub Actions', link: '/overview/intro-github-actions' },
        ],
      },
      {
        text: 'Mise en pratique',
        items: [
          { text: 'Aide-mémoire git et pixi', link: '/practical_session/cheat-sheet' },
          { text: 'Mise en place', link: '/practical_session/initialisation' },
          { text: 'Première action GitHub', link: '/practical_session/first-action' },
          { text: 'pre-commit, formatage et linter', link: '/practical_session/pre-commit' },
          { text: 'Documentation', link: '/practical_session/documentation' },
          { text: 'Travaux longs', link: '/practical_session/long-work' },
          { text: 'Version et packaging', link: '/practical_session/packaging' },
          { text: 'Bonus : readme et templates', link: '/practical_session/readme-templates' },
          { text: 'Bonus : le cadre et les agents', link: '/practical_session/agents' },
        ],
      },
      { text: 'Conclusion', link: '/conclusion' },
    ],

    socialLinks: [{ icon: 'github', link: repo }],
    editLink: { pattern: `${repo}/edit/main/docs/:path`, text: 'Modifier cette page sur GitHub' },
    search: { provider: 'local' },

    outline: { label: 'Sur cette page', level: [2, 3] },
    docFooter: { prev: 'Page précédente', next: 'Page suivante' },
    lastUpdated: { text: 'Mis à jour le' },
    darkModeSwitchLabel: 'Apparence',
    sidebarMenuLabel: 'Menu',
    returnToTopLabel: 'Retour en haut',
  },
})
