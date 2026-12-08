<!-- Opens a part of the day: title and one line (duration, course chapter). -->
<template>
  <div class="slidev-layout dv-default dv-section">
    <div class="dv-body"><slot /></div>
    <SlideFooter />
  </div>
</template>

<style>
.dv-default { display: grid; grid-template-rows: 1fr auto; }
.dv-section .dv-body { gap: 24px; }
.dv-section h1 { font-size: 72px; line-height: 1.05; }
.dv-section p { font-size: 28px; color: var(--dv-muted); }
</style>
