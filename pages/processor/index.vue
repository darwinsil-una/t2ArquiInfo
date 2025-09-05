<script setup lang="ts">
import { getUnique } from '~/composables/useUnique';
const { data: docs } = await useAsyncData('cpu-all', () => queryContent('/laptops').only(['processor']).find())
const procs = computed(() => getUnique(docs.value || [], 'processor'))
</script>
<template>
  <section>
    <h1 class="text-2xl font-semibold mb-4">Procesadores</h1>
    <ul class="grid grid-cols-2 md:grid-cols-3 gap-3">
      <li v-for="p in procs" :key="p" class="border rounded p-3">
        <NuxtLink :to="`/processor/${encodeURIComponent(p)}`">{{ p }}</NuxtLink>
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
  color: #1e293b;
  background: 
    radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(255, 119, 48, 0.15) 0%, transparent 50%),
    radial-gradient(circle at 40% 40%, rgba(120, 253, 255, 0.1) 0%, transparent 50%),
    #f8fafc;
  min-height: 100vh;
}

/* Layout principal */
section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 1rem;
}

/* Tipografía */
h1 {
  font-size: 2.25rem;
  font-weight: 700;
  margin-bottom: 2.5rem;
  color: #0f172a;
  text-align: center;
  position: relative;
  text-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

h1::before {
  content: '⚡';
  position: absolute;
  left: -3rem;
  top: 50%;
  transform: translateY(-50%);
  font-size: 1.8rem;
  animation: pulse 2s infinite;
}

h1::after {
  content: '';
  display: block;
  width: 80px;
  height: 4px;
  background: linear-gradient(90deg, #f59e0b, #ef4444, #8b5cf6);
  margin: 1.5rem auto 0;
  border-radius: 2px;
  animation: shimmer 3s linear infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; transform: translateY(-50%) scale(1); }
  50% { opacity: 0.7; transform: translateY(-50%) scale(1.1); }
}

@keyframes shimmer {
  0% { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}

/* Grid de procesadores */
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

@media (min-width: 1200px) {
  ul.grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

/* Cards de procesadores */
li.border {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 20px;
  padding: 1.75rem 1.25rem;
  transition: all 0.4s cubic-bezier(0.23, 1, 0.32, 1);
  position: relative;
  overflow: hidden;
  box-shadow: 
    0 4px 15px rgba(0, 0, 0, 0.1),
    inset 0 1px 0 rgba(255, 255, 255, 0.6);
}

/* Efecto de circuito animado */
li.border::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    90deg,
    transparent,
    rgba(59, 130, 246, 0.2),
    transparent
  );
  transition: left 0.5s ease;
}

li.border:hover::before {
  left: 100%;
}

/* Efecto de glow tech */
li.border::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(45deg, 
    transparent, 
    rgba(59, 130, 246, 0.05), 
    transparent,
    rgba(168, 85, 247, 0.05),
    transparent
  );
  opacity: 0;
  transition: opacity 0.3s ease;
  pointer-events: none;
}

li.border:hover {
  transform: translateY(-6px) scale(1.02);
  box-shadow: 
    0 20px 40px rgba(59, 130, 246, 0.2),
    0 8px 16px rgba(0, 0, 0, 0.15),
    inset 0 1px 0 rgba(255, 255, 255, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
}

li.border:hover::after {
  opacity: 1;
}

/* Enlaces */
a {
  color: #334155;
  text-decoration: none;
  font-weight: 600;
  font-size: 0.95rem;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  min-height: 60px;
  position: relative;
  z-index: 2;
  transition: all 0.3s ease;
  line-height: 1.3;
}

a:hover {
  color: #3b82f6;
  text-shadow: 0 0 8px rgba(59, 130, 246, 0.5);
}

/* Iconos específicos por fabricante */
a::before {
  content: '🔧';
  margin-right: 0.5rem;
  font-size: 1.1rem;
  filter: grayscale(50%);
  transition: filter 0.3s ease;
}

/* Intel */
li.border:has(a[href*="intel" i])::before,
li.border:has(a:contains("Intel"))::before {
  content: '🔵';
}

/* AMD */
li.border:has(a[href*="amd" i])::before,
li.border:has(a:contains("AMD"))::before {
  content: '🔴';
}

/* Apple */
li.border:has(a[href*="apple" i])::before,
li.border:has(a:contains("Apple"))::before {
  content: '🍎';
}

li.border:hover a::before {
  filter: grayscale(0%);
  transform: scale(1.2);
}

/* Colores específicos por fabricante */
li.border:nth-child(4n+1) {
  border-left: 4px solid #3b82f6; /* Azul Intel */
}

li.border:nth-child(4n+2) {
  border-left: 4px solid #ef4444; /* Rojo AMD */
}

li.border:nth-child(4n+3) {
  border-left: 4px solid #10b981; /* Verde genérico */
}

li.border:nth-child(4n+4) {
  border-left: 4px solid #8b5cf6; /* Púrpura Apple/ARM */
}

/* Estados de focus para accesibilidad */
a:focus,
li.border:focus-within {
  outline: 3px solid #3b82f6;
  outline-offset: 4px;
  border-radius: 24px;
}

/* Responsive para móviles */
@media (max-width: 767px) {
  section {
    padding: 2rem 1rem;
  }
  
  h1 {
    font-size: 2rem;
  }
  
  h1::before {
    left: -2rem;
    font-size: 1.5rem;
  }
  
  li.border {
    padding: 1.5rem 1rem;
  }
  
  a {
    font-size: 0.9rem;
    min-height: 50px;
  }
}

/* Animaciones de entrada */
section {
  animation: fadeInUp 0.8s ease-out;
}

li.border {
  animation: techSlide 0.6s ease-out forwards;
  animation-delay: calc(var(--item-index, 0) * 0.08s);
  opacity: 0;
  transform: translateX(-30px);
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes techSlide {
  from {
    opacity: 0;
    transform: translateX(-30px) scale(0.95);
  }
  to {
    opacity: 1;
    transform: translateX(0) scale(1);
  }
}

/* Animaciones escalonadas */
li.border:nth-child(1) { animation-delay: 0.1s; }
li.border:nth-child(2) { animation-delay: 0.18s; }
li.border:nth-child(3) { animation-delay: 0.26s; }
li.border:nth-child(4) { animation-delay: 0.34s; }
li.border:nth-child(5) { animation-delay: 0.42s; }
li.border:nth-child(6) { animation-delay: 0.5s; }
li.border:nth-child(7) { animation-delay: 0.58s; }
li.border:nth-child(8) { animation-delay: 0.66s; }
li.border:nth-child(9) { animation-delay: 0.74s; }
li.border:nth-child(10) { animation-delay: 0.82s; }

/* Efectos adicionales para pantallas grandes */
@media (min-width: 1024px) {
  li.border:hover {
    transform: translateY(-8px) scale(1.03);
  }
  
  /* Efecto de conectividad entre cards */
  ul.grid:hover li.border:not(:hover) {
    opacity: 0.7;
    transform: scale(0.98);
  }
}
</style>