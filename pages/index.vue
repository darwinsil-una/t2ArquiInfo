<script setup lang="ts">
const { data: stats } = await useAsyncData('stats', async () => {
  const all = await queryContent('/laptops').only(['brand', 'os', 'processor', 'screen_cm']).find()
  const uniq = (arr, key) => [...new Set(arr.map(i => i[key]).filter(Boolean))].sort()
  return {
    total: all.length,
    brands: uniq(all, 'brand').length,
    os: uniq(all, 'os').length,
    processors: uniq(all, 'processor').length,
    screens: uniq(all, 'screen_cm').length
  }
})
</script>

<template>
  <section>
    <h1 class="text-2xl font-semibold mb-2">Catálogo de Laptops</h1>
    <p class="mb-6">Explora por marca, sistema operativo, tamaño de pantalla o procesador.</p>

    <ul class="grid grid-cols-2 md:grid-cols-4 gap-4">
      <li class="border rounded-lg p-4">
        <NuxtLink to="/brand" class="font-medium">Por Marca</NuxtLink>
      </li>
      <li class="border rounded-lg p-4">
        <NuxtLink to="/os" class="font-medium">Por Sistema Operativo</NuxtLink>
      </li>
      <li class="border rounded-lg p-4">
        <NuxtLink to="/screen" class="font-medium">Por Tamaño de Pantalla</NuxtLink>
      </li>
      <li class="border rounded-lg p-4">
        <NuxtLink to="/processor" class="font-medium">Por Procesador</NuxtLink>
      </li>
    </ul>

    <div class="mt-8 text-sm opacity-80">
      <p><strong>Resumen:</strong> {{ stats?.total || 0 }} equipos · {{ stats?.brands || 0 }} marcas · {{ stats?.os || 0
        }} SO · {{ stats?.processors || 0 }} CPU · {{ stats?.screens || 0 }} tamaños.</p>
    </div>

    <div class="mt-10">
      <h2 class="text-xl font-semibold mb-2">Todos los equipos</h2>
      <ContentList path="/laptops" :query="{ sort: { title: 1 } }" v-slot="{ list }">
        <ul class="equipos">
          <li v-for="doc in list" :key="doc._path">
            <NuxtLink :to="doc._path">{{ doc.title }}</NuxtLink>
          </li>
        </ul>
      </ContentList>
    </div>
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
  background: #fafafa;
}

/* Layout principal */
section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

/* Tipografía */
h1 {
  font-size: 2rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
  color: #111827;
}

h2 {
  font-size: 1.5rem;
  font-weight: 600;
  margin-bottom: 1rem;
  color: #111827;
}

p {
  margin-bottom: 1.5rem;
  color: #6b7280;
}

/* Grid de categorías */
ul.grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
  list-style: none;
  margin-bottom: 2rem;
}

@media (min-width: 768px) {
  ul.grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

/* Cards de categorías */
li.border {
  background: white;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  padding: 1.5rem;
  transition: all 0.2s ease;
  position: relative;
  overflow: hidden;
}

li.border::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #3b82f6, #06b6d4);
  transform: scaleX(0);
  transition: transform 0.3s ease;
}

li.border:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
  border-color: #d1d5db;
}

li.border:hover::before {
  transform: scaleX(1);
}

/* Enlaces */
a {
  color: #1f2937;
  text-decoration: none;
  font-weight: 500;
  display: block;
  transition: color 0.2s ease;
}

a:hover {
  color: #3b82f6;
}

/* Resumen estadísticas */
.mt-8 {
  margin-top: 2rem;
  padding: 1rem;
  background: white;
  border-radius: 8px;
  border-left: 4px solid #3b82f6;
}

.text-sm {
  font-size: 0.875rem;
}

.opacity-80 {
  opacity: 0.8;
}

/* Lista de todos los equipos */
.mt-10 {
  margin-top: 2.5rem;
}

.space-y-2>*+* {
  margin-top: 0.5rem;
}

ul.space-y-2 {
  list-style: none;
  background: white;
  border-radius: 8px;
  padding: 1.5rem;
  border: 1px solid #e5e7eb;
}

ul.space-y-2 li {
  padding: 0.75rem 0;
  border-bottom: 1px solid #f3f4f6;
}

ul.space-y-2 li:last-child {
  border-bottom: none;
}

ul.space-y-2 a {
  font-weight: normal;
  padding: 0.5rem 0;
  border-radius: 6px;
  transition: all 0.2s ease;
}

ul.space-y-2 a:hover {
  background: #f8fafc;
  padding-left: 1rem;
}
/* === Lista de todos los equipos (en tarjetas y columnas) === */
ul.equipos {
  list-style: none;
  margin: 0;
  padding: 1rem;
  background: white;
  border: 1px solid #e5e7eb;
  border-radius: 12px;

  /* Grid responsive */
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 12px;
}

/* Tarjeta */
ul.equipos li {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
  padding: 0.9rem 1rem;
  transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}

/* Hover */
ul.equipos li:hover {
  transform: translateY(-2px);
  border-color: #d1d5db;
  box-shadow: 0 10px 22px rgba(0,0,0,.06);
}

/* Enlace */
ul.equipos li a {
  display: block;
  color: #1f2937;
  font-weight: 600;
  text-decoration: none;
  line-height: 1.35;
  transition: color .18s ease, padding-left .18s ease;
}

ul.equipos li a:hover {
  color: #0ea5e9;        /* celeste */
  padding-left: .25rem;  /* ligero desplazamiento */
}

/* Estados de foco (accesibilidad) */
ul.equipos li a:focus {
  outline: 2px solid #3b82f6;
  outline-offset: 2px;
  border-radius: 6px;
}

/* Responsive fino */
@media (min-width: 640px) {
  ul.equipos { gap: 14px; }
}
@media (min-width: 1024px) {
  ul.equipos { gap: 16px; }
}

/* Responsive mejoras */
@media (max-width: 767px) {
  section {
    padding: 1rem;
  }

  h1 {
    font-size: 1.75rem;
  }

  li.border {
    padding: 1rem;
  }
}

/* Estados de focus para accesibilidad */
a:focus,
li.border:focus-within {
  outline: 2px solid #3b82f6;
  outline-offset: 2px;
}

/* Animación sutil de entrada */
section {
  animation: fadeIn 0.5s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>