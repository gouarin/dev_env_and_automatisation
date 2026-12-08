<template>
  <div class="slidev-layout dv-default">
    <div class="dv-body"><slot /></div>
    <SlideFooter />
  </div>
</template>

<style>
.dv-default { display: grid; grid-template-rows: 1fr auto; }
</style>
