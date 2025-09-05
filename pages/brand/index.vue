<script setup lang="ts">
import { getUnique } from '~/composables/useUnique'
const { data: docs } = await useAsyncData('brands-all', () => queryContent('/laptops').only(['brand']).find())
const brands = computed(() => getUnique(docs.value || [], 'brand'))
</script>
<template>
  <section>
    <h1 class="text-2xl font-semibold mb-4">Marcas</h1>
    <ul class="grid grid-cols-2 md:grid-cols-3 gap-3">
      <li v-for="b in brands" :key="b" class="border rounded p-3">
        <NuxtLink :to="`/brand/${encodeURIComponent(b)}`">{{ b }}</NuxtLink>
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
  background: 
    linear-gradient(45deg, #f8fafc 25%, transparent 25%),
    linear-gradient(-45deg, #f8fafc 25%, transparent 25%),
    linear-gradient(45deg, transparent 75%, #f1f5f9 75%),
    linear-gradient(-45deg, transparent 75%, #f1f5f9 75%);
  background-size: 60px 60px;
  background-position: 0 0, 0 30px, 30px -30px, -30px 0px;
  min-height: 100vh;
  position: relative;
}

body::after {
  content: '';
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, rgba(79, 172, 254, 0.1) 0%, rgba(0, 242, 96, 0.05) 100%);
  pointer-events: none;
  z-index: -1;
}

/* Layout principal */
section {
  max-width: 1100px;
  margin: 0 auto;
  padding: 3rem 1rem;
  position: relative;
}

/* Tipografía */
h1 {
  font-size: 2.5rem;
  font-weight: 800;
  margin-bottom: 3rem;
  color: #0f172a;
  text-align: center;
  position: relative;
  letter-spacing: -0.025em;
}

h1::before {
  content: '🏢';
  display: block;
  font-size: 3rem;
  margin-bottom: 1rem;
  animation: brandPulse 3s ease-in-out infinite;
}

h1::after {
  content: '';
  position: absolute;
  bottom: -1rem;
  left: 50%;
  transform: translateX(-50%);
  width: 100px;
  height: 4px;
  background: linear-gradient(90deg, #3b82f6, #10b981, #f59e0b, #ef4444);
  border-radius: 2px;
  animation: brandGradient 3s ease-in-out infinite;
}

@keyframes brandPulse {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.1);
    opacity: 0.8;
  }
}

@keyframes brandGradient {
  0%, 100% {
    background: linear-gradient(90deg, #3b82f6, #10b981, #f59e0b, #ef4444);
  }
  25% {
    background: linear-gradient(90deg, #10b981, #f59e0b, #ef4444, #3b82f6);
  }
  50% {
    background: linear-gradient(90deg, #f59e0b, #ef4444, #3b82f6, #10b981);
  }
  75% {
    background: linear-gradient(90deg, #ef4444, #3b82f6, #10b981, #f59e0b);
  }
}

/* Grid de marcas */
ul.grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.5rem;
  list-style: none;
}

@media (min-width: 768px) {
  ul.grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 2rem;
  }
}

@media (min-width: 1024px) {
  ul.grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

/* Cards de marcas */
li.border {
  background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
  border: 2px solid #e5e7eb;
  border-radius: 20px;
  padding: 2rem 1.5rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  box-shadow: 
    0 4px 15px rgba(0, 0, 0, 0.08),
    0 1px 6px rgba(0, 0, 0, 0.04);
}

/* Efecto de brillo diagonal */
li.border::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(
    45deg,
    transparent 30%,
    rgba(255, 255, 255, 0.5) 50%,
    transparent 70%
  );
  transform: translateX(-100%) translateY(-100%) rotate(45deg);
  transition: transform 0.6s ease;
}

li.border:hover::before {
  transform: translateX(0) translateY(0) rotate(45deg);
}

li.border:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: 
    0 20px 40px rgba(0, 0, 0, 0.15),
    0 8px 16px rgba(0, 0, 0, 0.1);
  border-color: #3b82f6;
  background: linear-gradient(135deg, #ffffff 0%, #f0f9ff 100%);
}

/* Enlaces */
a {
  color: #374151;
  text-decoration: none;
  font-weight: 700;
  font-size: 1.125rem;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  min-height: 70px;
  position: relative;
  transition: all 0.3s ease;
  line-height: 1.2;
  letter-spacing: -0.01em;
}

a:hover {
  color: #3b82f6;
  transform: scale(1.05);
}

/* Iconos por marca */
a::before {
  margin-right: 0.75rem;
  font-size: 1.5rem;
  transition: all 0.3s ease;
  filter: grayscale(30%);
}

/* Apple */
li:has(a[href*="apple" i]) a::before,
li.border a:contains("Apple")::before {
  content: '🍎';
}

/* Dell */
li:has(a[href*="dell" i]) a::before,
li.border a:contains("Dell")::before {
  content: '💻';
}

/* HP */
li:has(a[href*="hp" i]) a::before,
li.border a:contains("HP")::before {
  content: '🖥️';
}

/* Lenovo */
li:has(a[href*="lenovo" i]) a::before,
li.border a:contains("Lenovo")::before {
  content: '🔧';
}

/* Asus */
li:has(a[href*="asus" i]) a::before,
li.border a:contains("Asus")::before,
li.border a:contains("ASUS")::before {
  content: '⚡';
}

/* Acer */
li:has(a[href*="acer" i]) a::before,
li.border a:contains("Acer")::before {
  content: '🎯';
}

/* MSI */
li:has(a[href*="msi" i]) a::before,
li.border a:contains("MSI")::before {
  content: '🎮';
}

/* Microsoft */
li:has(a[href*="microsoft" i]) a::before,
li.border a:contains("Microsoft")::before {
  content: '🪟';
}

/* Samsung */
li:has(a[href*="samsung" i]) a::before,
li.border a:contains("Samsung")::before {
  content: '📱';
}

/* Genérico */
a::before {
  content: '🏷️';
}

li.border:hover a::before {
  transform: scale(1.3) rotate(10deg);
  filter: grayscale(0%);
}

/* Colores por fila */
li.border:nth-child(4n+1) {
  border-left: 5px solid #3b82f6;
}

li.border:nth-child(4n+2) {
  border-left: 5px solid #10b981;
}

li.border:nth-child(4n+3) {
  border-left: 5px solid #f59e0b;
}

li.border:nth-child(4n+4) {
  border-left: 5px solid #ef4444;
}

/* Estados de focus para accesibilidad */
a:focus,
li.border:focus-within {
  outline: 3px solid #3b82f6;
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
  
  h1::before {
    font-size: 2.5rem;
  }
  
  li.border {
    padding: 1.75rem 1.25rem;
  }
  
  a {
    font-size: 1rem;
    min-height: 60px;
  }
  
  a::before {
    font-size: 1.3rem;
    margin-right: 0.5rem;
  }
}

/* Animaciones de entrada */
section {
  animation: brandFadeIn 0.8s ease-out;
}

li.border {
  animation: brandSlideIn 0.6s ease-out forwards;
  animation-delay: calc(var(--item-index, 0) * 0.08s);
  opacity: 0;
  transform: translateY(40px) scale(0.9);
}

@keyframes brandFadeIn {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes brandSlideIn {
  from {
    opacity: 0;
    transform: translateY(40px) scale(0.9);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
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
li.border:nth-child(11) { animation-delay: 0.9s; }
li.border:nth-child(12) { animation-delay: 0.98s; }

/* Efectos adicionales para pantallas grandes */
@media (min-width: 1024px) {
  /* Efecto de red empresarial */
  ul.grid:hover li.border:not(:hover) {
    opacity: 0.7;
    transform: scale(0.96);
  }
  
  /* Sombra más dramática en hover */
  li.border:hover {
    transform: translateY(-12px) scale(1.03);
  }
}
</style>