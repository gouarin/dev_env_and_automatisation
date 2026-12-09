# Conclusion

Lors de cet atelier, vous avez vu l'utilisation de différents outils en développement logiciel qui permettent d'améliorer grandement la qualité d'un logiciel open source : formatage de code, linter, documentation, tests... Les outils présentés étaient utilisés dans un cadre de développement d'un logiciel écrit en C++. Cependant, il est important de comprendre que l'ensemble du processus peut se faire dans n'importe quel langage. Il suffit juste de trouver la correspondance de ces outils dans le langage cible.

Enfin, nous avons pu montrer comment mettre un cadre de développement en imposant quelques contraintes pour le bien de tous, tout en laissant de la latitude. L'exercice est de trouver un juste milieu. Nous avons aussi construit un espace d'échange entre les différents acteurs du développement logiciel. Tout ceci en utilisant les outils proposés par GitHub.

Rappelons que nous aurions probablement pu faire la même chose avec les outils de GitLab et qu'il pourrait être intéressant de voir les différences. Nous le laissons à titre d'exercice, mais si une personne est motivée pour le faire, nous serions ravis de l'ajouter à cet atelier.

Si vous voyez des fautes de frappes, si vous trouvez que certaines parties ne sont pas très claires ou erronées ou si vous voyez des améliorations qui pourraient être faites, vous savez maintenant où vous rendre et comment faire :

https://github.com/gouarin/dev_env_and_automatisation/issues

Si vous avez apprécié le contenu de ce document, n'hésitez pas à mettre une petite étoile !!

Le readme et les templates d'issues et de pull requests font l'objet d'un [chapitre bonus](practical_session/readme-templates.md), à faire en fin d'atelier si vous avez du temps, ou sur votre projet. Nous n'avons en revanche pas passé de temps sur les fichiers comme `CONTRIBUTING.md` ou `CODE_OF_CONDUCT.md`. Si vous pensez que c'est utile, faites-le savoir.

Un second [chapitre bonus](practical_session/agents.md) explique comment utiliser un agent de code en conservant le cadre mis en place pendant l'atelier. Il présente le prompt, le contexte et les outils, range chaque règle selon qui peut la contourner, puis configure votre projet avec le modèle [dev-framework-with-ai](https://github.com/gouarin/dev-framework-with-ai), et montre en vidéo un agent qui corrige un bug en respectant le cadre. La formation [hands-on-harness](https://ai-for-dev.github.io/hands-on-harness) va plus loin sur la construction d'un harnais d'agent.

Mais, sachez que tous ces éléments ainsi que ceux trouvés dans l'atelier sont tous dans un répertoire qui montre le projet dans son état final

<figure>

![](./practical_session/figures/final.png)

<figcaption>

https://github.com/gouarin/splinart-cpp

</figcaption>
</figure>
