<!-- A title above a figure that takes the rest of the slide. -->
<template>
  <div class="slidev-layout dv-figure">
    <div class="dv-figure-body"><slot /></div>
    <SlideFooter />
  </div>
</template>

<style>
.dv-figure { display: grid; grid-template-rows: 1fr auto; }
.dv-figure-body { display: flex; flex-direction: column; justify-content: center; gap: 28px; min-height: 0; }
.dv-figure-body h2 { font-size: 36px; }
</style>
