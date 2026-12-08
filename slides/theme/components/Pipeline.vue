<script setup lang="ts">
// A chain of jobs or steps, left to right. Each stage is one label or a
// column of labels (jobs that run in parallel). "name|caption" adds a caption.
const props = defineProps<{ stages: (string | string[])[], mono?: boolean }>()

const columns = props.stages.map(stage => [stage].flat().map((label) => {
  const [name, caption] = label.split('|')
  return { name, caption }
}))
</script>

<template>
  <div class="dv-pipeline" :class="{ 'is-mono': mono }">
    <template v-for="(column, i) in columns" :key="i">
      <svg v-if="i > 0" class="dv-pipeline-arrow" viewBox="0 0 56 16" aria-hidden="true">
        <line x1="2" y1="8" x2="46" y2="8" />
        <path d="M 44 2 L 54 8 L 44 14 z" />
      </svg>
      <div class="dv-pipeline-column">
        <div v-for="node in column" :key="node.name" class="dv-pipeline-node">
          <span class="dv-pipeline-name">{{ node.name }}</span>
          <span v-if="node.caption" class="dv-pipeline-caption">{{ node.caption }}</span>
        </div>
      </div>
    </template>
  </div>
</template>

<style>
.dv-pipeline { display: flex; align-items: center; gap: 14px; }
.dv-pipeline-column { display: flex; flex-direction: column; gap: 12px; }
.dv-pipeline-node {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
  padding: 10px 22px;
  border: 1.6px solid var(--dv-ink);
  border-radius: 6px;
  background: var(--dv-bg);
}
.dv-pipeline-name { font-size: 24px; line-height: 1.2; }
.dv-pipeline.is-mono .dv-pipeline-name { font-family: var(--dv-mono); font-size: 21px; font-weight: 500; }
.dv-pipeline-caption { font-size: 17px; line-height: 1.2; color: var(--dv-muted); }
.dv-pipeline-arrow { width: 56px; flex: none; }
.dv-pipeline-arrow line { stroke: var(--dv-muted); stroke-width: 2; }
.dv-pipeline-arrow path { fill: var(--dv-muted); }
</style>
