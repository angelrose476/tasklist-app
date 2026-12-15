// Turns "2026-12-24" into "Today", "Tomorrow" or "Dec 24, 2026". null becomes a dash.
export function formatDueDate(value) {
 if (!value) return '-'
 const [year, month, day] = value.split('-').map(Number)
 const due = new Date(year, month - 1, day)
 const today = new Date()
 today.setHours(0, 0, 0, 0)
 const diffInDays = Math.round((due - today) / 86400000)
 if (diffInDays === 0) return 'Today'
 if (diffInDays === 1) return 'Tomorrow'
 return due.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
}
