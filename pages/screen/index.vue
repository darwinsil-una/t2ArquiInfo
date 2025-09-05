<script setup lang="ts">
import { getUnique } from '~/composables/useUnique'
const { data: docs } = await useAsyncData('screens-all', () => queryContent('/laptops').only(['screen_cm']).find())
const sizes = computed(() => getUnique(docs.value || [], 'screen_cm'))
</script>
<template>
  <section>
    <h1 class="text-2xl font-semibold mb-4">Tamaños de Pantalla (cm)</h1>
    <ul class="grid grid-cols-2 md:grid-cols-3 gap-3">
      <li v-for="s in sizes" :key="s" class="border rounded p-3">
        <NuxtLink :to="`/screen/${encodeURIComponent(s)}`">{{ s }} cm</NuxtLink>
      </li>
    </ul>
  </section>
</template>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  line-height: 1.6;
  color: #1f2937;
  background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
  min-height: 100vh;
}

/* Layout principal */
section {
  max-width: 1000px;
  margin: 0 auto;
  padding: 3rem 1rem;
}

/* Tipografía */
h1 {
  font-size: 2rem;
  font-weight: 600;
  margin-bottom: 2rem;
  color: #0f172a;
  text-align: center;
  position: relative;
}

h1::after {
  content: '';
  display: block;
  width: 60px;
  height: 3px;
  background: linear-gradient(90deg, #3b82f6, #06b6d4);
  margin: 1rem auto 0;
  border-radius: 2px;
}

/* Grid de tamaños */
ul.grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
  list-style: none;
}

@media (min-width: 768px) {
  ul.grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
  }
}

@media (min-width: 1024px) {
  ul.grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

/* Cards de tamaños */
li.border {
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 16px;
  padding: 1.5rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

/* Efecto de onda en hover */
li.border::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background: radial-gradient(circle, rgba(59, 130, 246, 0.1) 0%, transparent 70%);
  transition: all 0.6s ease;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  z-index: 1;
}

li.border:hover::before {
  width: 300px;
  height: 300px;
}

li.border:hover {
  transform: translateY(-4px);
  box-shadow: 
    0 10px 30px rgba(59, 130, 246, 0.2),
    0 1px 8px rgba(0, 0, 0, 0.1);
  border-color: #3b82f6;
}

/* Enlaces */
a {
  color: #334155;
  text-decoration: none;
  font-weight: 600;
  font-size: 1.1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  min-height: 50px;
  position: relative;
  z-index: 2;
  transition: color 0.3s ease;
}

a:hover {
  color: #3b82f6;
}

/* Indicador visual para diferentes rangos de tamaño */
li.border:nth-child(3n+1) {
  border-left: 4px solid #10b981; /* Verde para pantallas pequeñas */
}

li.border:nth-child(3n+2) {
  border-left: 4px solid #f59e0b; /* Amarillo para pantallas medianas */
}

li.border:nth-child(3n+3) {
  border-left: 4px solid #ef4444; /* Rojo para pantallas grandes */
}

/* Mejora visual con iconos usando CSS */
a::before {
  content: '📺';
  margin-right: 0.5rem;
  font-size: 1.2rem;
  opacity: 0.7;
}

/* Estados de focus para accesibilidad */
a:focus,
li.border:focus-within {
  outline: 2px solid #3b82f6;
  outline-offset: 4px;
  border-radius: 20px;
}

/* Responsive para móviles */
@media (max-width: 767px) {
  section {
    padding: 2rem 1rem;
  }
  
  h1 {
    font-size: 1.75rem;
  }
  
  li.border {
    padding: 1.25rem;
  }
  
  a {
    font-size: 1rem;
    min-height: 45px;
  }
}

/* Animación de entrada */
section {
  animation: slideUp 0.6s ease-out;
}

li.border {
  animation: fadeInScale 0.4s ease-out forwards;
  animation-delay: calc(var(--item-index, 0) * 0.05s);
  opacity: 0;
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

@keyframes fadeInScale {
  from {
    opacity: 0;
    transform: scale(0.9);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

/* Efecto de carga escalonada */
li.border:nth-child(1) { animation-delay: 0.1s; }
li.border:nth-child(2) { animation-delay: 0.15s; }
li.border:nth-child(3) { animation-delay: 0.2s; }
li.border:nth-child(4) { animation-delay: 0.25s; }
li.border:nth-child(5) { animation-delay: 0.3s; }
li.border:nth-child(6) { animation-delay: 0.35s; }
li.border:nth-child(7) { animation-delay: 0.4s; }
li.border:nth-child(8) { animation-delay: 0.45s; }

/* Efecto adicional para pantallas grandes */
@media (min-width: 1024px) {
  li.border:hover {
    transform: translateY(-6px) scale(1.02);
  }
}
</style>
