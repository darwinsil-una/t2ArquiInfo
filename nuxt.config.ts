// nuxt.config.ts
export default defineNuxtConfig({
  modules: ['@nuxt/content'],
  compatibilityDate: '2025-09-03',
  content: {
    documentDriven: false
  },
  app: {
    head: {
      title: 'Laptops',
      meta: [{ name: 'viewport', content: 'width=device-width, initial-scale=1' }]
    }
  }
})