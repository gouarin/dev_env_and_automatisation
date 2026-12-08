<!-- Title and intro text in the default slot, two columns after `::left::` and `::right::`. -->
<template>
  <div class="slidev-layout dv-default">
    <div class="dv-body">
      <slot />
      <div class="dv-cols">
        <div><slot name="left" /></div>
        <div><slot name="right" /></div>
      </div>
    </div>
    <SlideFooter />
  </div>
</template>

<style>
.dv-default { display: grid; grid-template-rows: 1fr auto; }
.dv-cols { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 64px; }
</style>
