export function getUnique(list: any[], key: string) {
  return Array.from(new Set(list.map(i => i?.[key]).filter(Boolean))).sort()
}