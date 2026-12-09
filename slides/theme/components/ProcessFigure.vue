<script setup lang="ts">
// The life of an open source project, from one developer's idea to outside
// contributors. Each group belongs to a step (0 to 9, see plan.md):
// - `step`: last step shown (the others keep their place, invisible);
// - `focus`: step(s) set in the accent colour, the others are dimmed. A local
//   tool of step 2 can be focused alone by its name: 'format', 'lint',
//   'tests' or 'doc'.
import { computed } from 'vue'

type Tool = 'format' | 'lint' | 'tests' | 'doc'
type Focus = number | Tool

const props = withDefaults(defineProps<{ step?: number, focus?: Focus | Focus[] }>(), { step: 9 })

const focused = computed(() => props.focus === undefined ? [] : [props.focus].flat())

function state(n: number) {
  if (n > props.step) return 'is-hidden'
  if (focused.value.length === 0) return ''
  return focused.value.includes(n) ? 'is-focus' : 'is-dim'
}

// A local tool follows step 2, unless the focus names it.
function toolState(tool: Tool) {
  const base = state(2)
  if (base === 'is-hidden') return base
  return focused.value.includes(tool) ? 'is-focus' : base
}
</script>

<template>
  <svg class="dv-process" viewBox="0 0 1056 440" role="img" aria-label="Le processus de développement d'un projet open source">
    <defs>
      <marker id="dv-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
        <path class="head" d="M 0 0 L 10 5 L 0 10 z" />
      </marker>
    </defs>

    <!-- 0 · a developer with an idea -->
    <g :class="state(0)">
      <circle cx="40" cy="200" r="14" />
      <path d="M 14 246 a 26 24 0 0 1 52 0" />
      <text x="40" y="276" text-anchor="middle">Développeur</text>
    </g>

    <!-- 1 · the development environment, on the local machine -->
    <g :class="state(1)">
      <line class="arrow" x1="72" y1="222" x2="112" y2="222" marker-end="url(#dv-arrow)" />
      <rect class="frame" x="118" y="16" width="336" height="408" rx="10" />
      <text class="caption" x="136" y="44">Machine locale</text>
      <rect x="138" y="62" width="296" height="56" rx="6" />
      <text x="286" y="96" text-anchor="middle">Environnement</text>
    </g>

    <!-- 2 · local tools -->
    <g :class="toolState('format')"><rect x="138" y="144" width="142" height="48" rx="6" /><text x="209" y="174" text-anchor="middle">Formatage</text></g>
    <g :class="toolState('lint')"><rect x="292" y="144" width="142" height="48" rx="6" /><text x="363" y="174" text-anchor="middle">Analyse statique</text></g>
    <g :class="toolState('tests')"><rect x="138" y="204" width="142" height="48" rx="6" /><text x="209" y="234" text-anchor="middle">Tests</text></g>
    <g :class="toolState('doc')"><rect x="292" y="204" width="142" height="48" rx="6" /><text x="363" y="234" text-anchor="middle">Documentation</text></g>

    <!-- 3 · pre-commit applies them before each commit -->
    <g :class="state(3)">
      <rect x="138" y="290" width="296" height="56" rx="6" />
      <text x="286" y="324" text-anchor="middle">pre-commit</text>
      <text class="caption" x="286" y="378" text-anchor="middle">avant chaque commit</text>
    </g>

    <!-- 4 · the GitHub repository -->
    <g :class="state(4)">
      <line class="arrow" x1="456" y1="222" x2="534" y2="222" marker-end="url(#dv-arrow)" />
      <text class="caption" x="495" y="210" text-anchor="middle">push</text>
      <rect x="540" y="182" width="180" height="80" rx="6" />
      <text x="630" y="216" text-anchor="middle">Dépôt GitHub</text>
      <text class="caption" x="630" y="242" text-anchor="middle">pull requests</text>
    </g>

    <!-- 5 · continuous integration -->
    <g :class="state(5)">
      <line class="arrow" x1="630" y1="180" x2="630" y2="118" marker-end="url(#dv-arrow)" />
      <rect x="540" y="42" width="180" height="70" rx="6" />
      <text x="630" y="83" text-anchor="middle">Intégration continue</text>
    </g>

    <!-- 6 · published documentation -->
    <g :class="state(6)">
      <line class="arrow" x1="722" y1="77" x2="790" y2="77" marker-end="url(#dv-arrow)" />
      <rect x="796" y="42" width="150" height="70" rx="6" />
      <text x="871" y="83" text-anchor="middle">Documentation</text>
    </g>

    <!-- 7 · version and package -->
    <g :class="state(7)">
      <line class="arrow" x1="722" y1="222" x2="790" y2="222" marker-end="url(#dv-arrow)" />
      <rect x="796" y="182" width="150" height="80" rx="6" />
      <text x="871" y="216" text-anchor="middle">Version</text>
      <text x="871" y="242" text-anchor="middle">et paquet</text>
    </g>

    <!-- 8 · users -->
    <g :class="state(8)">
      <line class="arrow" x1="950" y1="92" x2="990" y2="136" marker-end="url(#dv-arrow)" />
      <line class="arrow" x1="950" y1="212" x2="990" y2="172" marker-end="url(#dv-arrow)" />
      <circle cx="1018" cy="134" r="12" />
      <path d="M 996 174 a 22 20 0 0 1 44 0" />
      <text x="1018" y="200" text-anchor="middle">Utilisateurs</text>
    </g>

    <!-- 9 · outside contributors come back through issues and pull requests -->
    <g :class="state(9)">
      <circle cx="1016" cy="332" r="12" />
      <path d="M 994 372 a 22 20 0 0 1 44 0" />
      <text x="1016" y="398" text-anchor="middle">Contributeurs</text>
      <path class="arrow" d="M 988 360 C 820 380 640 360 630 270" marker-end="url(#dv-arrow)" />
      <text class="caption" x="800" y="398" text-anchor="middle">issues, pull requests</text>
    </g>
  </svg>
</template>

<style>
.dv-process { width: 100%; height: auto; display: block; overflow: visible; }
.dv-process g { transition: opacity 0.35s ease; }
.dv-process rect, .dv-process circle, .dv-process path, .dv-process line {
  fill: var(--dv-bg);
  stroke: var(--dv-ink);
  stroke-width: 1.6;
}
.dv-process marker path.head { fill: var(--dv-muted); stroke: none; }
.dv-process .frame { fill: none; stroke: var(--dv-rule); stroke-width: 1.5; stroke-dasharray: 6 5; }
.dv-process .arrow { fill: none; stroke: var(--dv-muted); stroke-width: 1.6; }
.dv-process text {
  fill: var(--dv-ink);
  stroke: none;
  font-family: var(--dv-sans);
  font-size: 19px;
}
.dv-process text.caption { fill: var(--dv-muted); font-size: 16px; }
.dv-process .is-hidden { opacity: 0; }
.dv-process .is-dim { opacity: 0.35; }
.dv-process .is-focus rect:not(.frame), .dv-process .is-focus circle, .dv-process .is-focus path:not(.arrow) {
  fill: var(--dv-tint);
  stroke: var(--dv-accent);
  stroke-width: 2.4;
}
.dv-process .is-focus .arrow { stroke: var(--dv-accent); }
.dv-process .is-focus text:not(.caption) { font-weight: 600; }
</style>
