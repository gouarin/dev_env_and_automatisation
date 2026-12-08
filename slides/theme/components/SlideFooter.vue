<script setup lang="ts">
import { useSlideContext } from '@slidev/client'

const { $page } = useSlideContext()
</script>

<template>
  <footer class="dv-footer">
    <span>© Loïc Gouarin · CC BY-SA 4.0</span>
    <span class="dv-footer-number">{{ $page }}</span>
  </footer>
</template>

<style>
.dv-footer {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding-bottom: 32px;
  font-family: var(--dv-sans);
  font-size: 16px;
  line-height: 1;
  color: var(--dv-muted);
}
.dv-footer-number { font-variant-numeric: tabular-nums; }
</style>
