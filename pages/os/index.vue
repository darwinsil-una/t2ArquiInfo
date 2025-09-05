<script setup lang="ts">
import { getUnique } from '~/composables/useUnique';
const { data: docs } = await useAsyncData('os-all', () => queryContent('/laptops').only(['os']).find())
const items = computed(() => getUnique(docs.value || [], 'os'))
</script>
<template>
  <section>
    <h1 class="text-2xl font-semibold mb-4">Sistemas Operativos</h1>
    <ul class="grid grid-cols-2 md:grid-cols-3 gap-3">
      <li v-for="os in items" :key="os" class="border rounded p-3">
        <NuxtLink :to="`/os/${encodeURIComponent(os)}`">{{ os }}</NuxtLink>
      </li>
    </ul>
  </section>
</template>

<style scoped>
/* Reset y base */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  line-height: 1.6;
  color: #1f2937;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  position: relative;
}

body::before {
  content: '';
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: 
    radial-gradient(circle at 25% 25%, rgba(255,255,255,0.1) 0%, transparent 50%),
    radial-gradient(circle at 75% 75%, rgba(255,255,255,0.05) 0%, transparent 50%);
  pointer-events: none;
  z-index: -1;
}

/* Layout principal */
section {
  max-width: 1000px;
  margin: 0 auto;
  padding: 3rem 1rem;
}

/* Tipografía */
h1 {
  font-size: 2.25rem;
  font-weight: 700;
  margin-bottom: 2.5rem;
  text-align: center;
  text-shadow: 0 2px 10px rgba(0,0,0,0.3);
  position: relative;
}

h1::after {
  content: '';
  display: block;
  width: 60px;
  height: 3px;
  background: linear-gradient(90deg, #ff6b6b, #4ecdc4, #45b7d1);
  margin: 1rem auto 0;
  border-radius: 2px;
}

/* Grid de sistemas operativos */
ul.grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.25rem;
  list-style: none;
}

@media (min-width: 768px) {
  ul.grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
  }
}

/* Cards de sistemas operativos */
li.border {
  background: rgba(255, 255, 255, 0.95);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 16px;
  padding: 2rem 1.5rem;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
  backdrop-filter: blur(10px);
}

li.border::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #ff6b6b, #4ecdc4, #45b7d1, #96ceb4);
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 0.3s ease;
}

li.border:hover::before {
  transform: scaleX(1);
}

li.border:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
  background: rgba(255, 255, 255, 1);
}

/* Enlaces */
a {
  color: #374151;
  text-decoration: none;
  font-weight: 600;
  font-size: 1.1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  min-height: 60px;
  position: relative;
  transition: color 0.3s ease;
  line-height: 1.3;
}

a:hover {
  color: #667eea;
}

/* Iconos por sistema operativo */
a::before {
  margin-right: 0.75rem;
  font-size: 1.4rem;
  transition: transform 0.3s ease;
}

/* Detección de contenido para iconos */
li:has(a[href*="windows" i]) a::before,
li.border a:contains("Windows")::before {
  content: '🪟';
}

li:has(a[href*="mac" i]) a::before,
li.border a:contains("macOS")::before,
li.border a:contains("Mac")::before {
  content: '🍎';
}

li:has(a[href*="linux" i]) a::before,
li.border a:contains("Linux")::before,
li.border a:contains("Ubuntu")::before {
  content: '🐧';
}

li:has(a[href*="chrome" i]) a::before,
li.border a:contains("Chrome")::before {
  content: '🌐';
}

li:has(a[href*="android" i]) a::before,
li.border a:contains("Android")::before {
  content: '🤖';
}

/* Fallback genérico */
a::before {
  content: '💻';
}

li.border:hover a::before {
  transform: scale(1.2);
}

/* Colores específicos por posición */
li.border:nth-child(3n+1) {
  border-left: 4px solid #ff6b6b;
}

li.border:nth-child(3n+2) {
  border-left: 4px solid #4ecdc4;
}

li.border:nth-child(3n+3) {
  border-left: 4px solid #45b7d1;
}

/* Estados de focus para accesibilidad */
a:focus,
li.border:focus-within {
  outline: 2px solid #fff;
  outline-offset: 4px;
}

/* Responsive para móviles */
@media (max-width: 767px) {
  section {
    padding: 2rem 1rem;
  }
  
  h1 {
    font-size: 2rem;
  }
  
  li.border {
    padding: 1.5rem 1.25rem;
  }
  
  a {
    font-size: 1rem;
    min-height: 50px;
  }
  
  a::before {
    font-size: 1.2rem;
    margin-right: 0.5rem;
  }
}

/* Animaciones de entrada */
section {
  animation: fadeIn 0.6s ease-out;
}

li.border {
  animation: slideUp 0.5s ease-out forwards;
  animation-delay: calc(var(--item-index, 0) * 0.1s);
  opacity: 0;
  transform: translateY(30px);
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Animaciones escalonadas */
li.border:nth-child(1) { animation-delay: 0.1s; }
li.border:nth-child(2) { animation-delay: 0.2s; }
li.border:nth-child(3) { animation-delay: 0.3s; }
li.border:nth-child(4) { animation-delay: 0.4s; }
li.border:nth-child(5) { animation-delay: 0.5s; }
li.border:nth-child(6) { animation-delay: 0.6s; }
li.border:nth-child(7) { animation-delay: 0.7s; }
li.border:nth-child(8) { animation-delay: 0.8s; }

/* Efecto hover global */
@media (min-width: 1024px) {
  ul.grid:hover li.border:not(:hover) {
    opacity: 0.8;
    transform: scale(0.98);
  }
}
</style>