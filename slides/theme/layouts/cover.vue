<!-- First slide of a deck: title, subtitle, then author and licence at the bottom. -->
<template>
  <div class="slidev-layout dv-cover">
    <div class="dv-cover-body"><slot /></div>
    <footer class="dv-cover-foot">
      <span>Loïc Gouarin · CMAP, CNRS, École polytechnique</span>
      <span>CC BY-SA 4.0</span>
    </footer>
  </div>
</template>

<style>
.dv-cover { display: grid; grid-template-rows: 1fr auto; }
.dv-cover-body { align-self: center; display: flex; flex-direction: column; gap: 28px; }
.dv-cover-body h1 { font-size: 76px; line-height: 1.04; max-width: 15em; }
.dv-cover-body p { font-size: 32px; color: var(--dv-muted); }
.dv-cover-foot { display: flex; justify-content: space-between; padding-bottom: 40px; font-size: 20px; color: var(--dv-muted); }
</style>
