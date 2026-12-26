<script setup>
import { computed, reactive, ref } from 'vue'
import './dashboard.css'

const search = ref('')
const selectedId = ref('')
const notice = ref('')
const activeView = ref('dashboard')
const dashboardMetrics = [
  { label: "Today's check-in", value: '200', note: 'Unit Number: 1,000', icon: '◷', tone: 'cyan' },
  { label: "Today's check-out", value: '34', note: 'Unit Number: 520', icon: '↗', tone: 'green' },
  { label: 'Total guests', value: '3,432', note: 'Unit Number: 152', icon: '♧', tone: 'pink' },
  { label: 'Total amount', value: 'ETB 668,726', note: 'Unit Number: 266', icon: 'ETB', tone: 'yellow' },
]
const money = new Intl.NumberFormat('en-ET', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
const reservations = ref([
  {
    id: 'SJ-10482',
    guest: 'Thomas Morgan',
    status: 'Needs review',
    checkIn: '2026-11-18',
    nights: 2,
    email: 'thomas@example.com',
    rate: 'Standard rate',
    request: 'Room with a view',
    rooms: [{ type: 'Double room', guests: [{ firstName: 'Thomas', lastName: 'Morgan' }] }],
  },
  {
    id: 'SJ-10483',
    guest: 'John Smith',
    status: 'Incomplete',
    checkIn: '2026-11-21',
    nights: 2,
    email: 'john@example.com',
    rate: 'Standard rate',
    request: '',
    rooms: [{ type: 'Standard room', guests: [{ firstName: 'John', lastName: 'Smith' }] }],
  },
  {
    id: 'SJ-10484',
    guest: 'Jane Doe',
    status: 'Confirmed',
    checkIn: '2026-12-04',
    nights: 3,
    email: 'jane@example.com',
    rate: 'Standard rate',
    request: '',
    rooms: [{ type: 'Twin room', guests: [{ firstName: 'Jane', lastName: 'Doe' }] }],
  },
])

function createBooking() {
  return {
    id: `SJ-${Math.floor(10000 + Math.random() * 90000)}`,
    email: '',
    checkIn: '',
    nights: 1,
    rate: 'Standard rate',
    request: '',
    rooms: [{ type: 'Double room', guests: [{ firstName: '', lastName: '' }] }],
  }
}

const booking = reactive(createBooking())
const isEditing = computed(() => Boolean(selectedId.value))
const filteredReservations = computed(() => {
  const term = search.value.trim().toLowerCase()
  if (!term) return reservations.value
  return reservations.value.filter((reservation) =>
    `${reservation.guest} ${reservation.id} ${reservation.status}`.toLowerCase().includes(term),
  )
})

const checkOut = computed(() => {
  if (!booking.checkIn) return ''
  const [year, month, day] = booking.checkIn.split('-').map(Number)
  const date = new Date(Date.UTC(year, month - 1, day + Number(booking.nights || 1)))
  return date.toISOString().slice(0, 10)
})

function formatMoney(value) {
  return `ETB ${money.format(value)}`
}

function formatDate(date) {
  if (!date) return 'Date pending'
  return new Intl.DateTimeFormat('en', { month: 'short', day: 'numeric' }).format(
    new Date(`${date}T00:00:00`),
  )
}

function startNewBooking() {
  activeView.value = 'bookings'
  Object.assign(booking, createBooking())
  selectedId.value = ''
  notice.value = ''
}

function selectReservation(reservation) {
  activeView.value = 'bookings'
  selectedId.value = reservation.id
  Object.assign(booking, JSON.parse(JSON.stringify(reservation)))
  notice.value = ''
}

function downloadReport() {
  const rows = [
    ['Metric', 'Value'],
    ["Today's check-in", '200'],
    ["Today's check-out", '34'],
    ['Total guests', '3432'],
    ['Total amount (ETB)', '668726'],
    ['Reservations', '362'],
    ['Total sales this week (ETB)', '86000'],
    ['Revenue (ETB)', '12480'],
    ['Total bookings (ETB)', '20395.50'],
  ]
  const csv = rows.map((row) => row.map((cell) => `"${cell.replaceAll('"', '""')}"`).join(',')).join('\n')
  const url = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8' }))
  const link = document.createElement('a')
  link.href = url
  link.download = 'soljam-hotel-report.csv'
  link.click()
  window.setTimeout(() => URL.revokeObjectURL(url), 1000)
}

function addRoom() {
  booking.rooms.push({ type: 'Double room', guests: [{ firstName: '', lastName: '' }] })
}

function removeRoom(index) {
  if (booking.rooms.length > 1) booking.rooms.splice(index, 1)
}

function addGuest(room) {
  room.guests.push({ firstName: '', lastName: '' })
}

function removeGuest(room, index) {
  if (room.guests.length > 1) room.guests.splice(index, 1)
}

function saveBooking() {
  const firstGuest = booking.rooms[0]?.guests[0]
  const guest = [firstGuest?.firstName, firstGuest?.lastName].filter(Boolean).join(' ') || 'New guest'
  const saved = {
    ...JSON.parse(JSON.stringify(booking)),
    guest,
    status: 'Needs review',
  }

  if (selectedId.value) {
    const index = reservations.value.findIndex(({ id }) => id === selectedId.value)
    if (index !== -1) reservations.value[index] = saved
    notice.value = 'Changes saved for this session.'
  } else {
    reservations.value.unshift(saved)
    selectedId.value = saved.id
    notice.value = 'Reservation added for this session.'
  }
}
</script>

<template>
  <main class="dashboard staff-shell">
    <aside class="staff-sidebar">
      <a class="dashboard-brand" href="#home">
        <span class="dashboard-mark">S</span>
        <span>Soljam <span class="brand-muted">· Staff</span></span>
      </a>
      <p class="sidebar-label">DASHBOARDS</p>
      <button class="sidebar-link" type="button" :class="{ active: activeView === 'dashboard' }" @click="activeView = 'dashboard'">
        <span aria-hidden="true">◷</span> Dashboard
      </button>
      <p class="sidebar-label sidebar-label-spaced">HOTEL MANAGEMENT</p>
      <button class="sidebar-link" type="button" :class="{ active: activeView === 'dashboard' }" @click="activeView = 'dashboard'">
        <span aria-hidden="true">▦</span> Overview
      </button>
      <button class="sidebar-link" type="button" :class="{ active: activeView === 'bookings' }" @click="activeView = 'bookings'">
        <span aria-hidden="true">▤</span> Bookings
      </button>
      <div class="sidebar-promo">
        <strong>Welcome to Soljam</strong>
        <p>Manage your hotel activity and reservations from one place.</p>
        <button type="button" @click="startNewBooking">＋ New booking</button>
      </div>
      <a class="sidebar-account" href="#account">
        <span class="account-avatar">S</span>
        <span><strong>Soljam Hotel</strong><small>Staff dashboard</small></span>
      </a>
    </aside>

    <div class="staff-main">
      <header class="dashboard-header">
        <a class="mobile-dashboard-brand" href="#home">
          <span class="dashboard-mark">S</span>
          <span>Soljam <span class="brand-muted">· Staff</span></span>
        </a>
        <label class="dashboard-search">
          <span class="sr-only">Search reservations</span>
          <input v-model="search" type="search" placeholder="Search reservations..." />
        </label>
        <div class="header-actions">
          <a class="dashboard-account" href="#account">Account</a>
        </div>
      </header>

      <section v-if="activeView === 'dashboard'" class="analytics-dashboard">
        <div class="analytics-heading">
          <div>
            <h1>Hotel Management</h1>
            <p>Here’s what’s happening at your hotel today.</p>
          </div>
          <div class="analytics-actions">
            <button type="button" class="analytics-button add-button" @click="startNewBooking">＋ <span>Add New</span></button>
            <button type="button" class="analytics-button" @click="downloadReport">▤ <span>Reports</span></button>
          </div>
        </div>

        <div class="metric-grid">
          <article v-for="metric in dashboardMetrics" :key="metric.label" class="metric-card" :class="`metric-${metric.tone}`">
            <span class="metric-icon" aria-hidden="true">{{ metric.icon }}</span>
            <span class="metric-more" aria-hidden="true">⋮</span>
            <p>{{ metric.label }}</p>
            <strong>{{ metric.value }}</strong>
            <small>{{ metric.note }}</small>
          </article>
        </div>

        <div class="analytics-grid">
          <section class="analytics-card reservations-summary">
            <h2>Reservations</h2>
            <div class="donut-wrap">
              <div class="donut-chart" role="img" aria-label="Reservation status chart: 362 reservations">
                <div class="donut-hole"><strong>362</strong><span>Reservations</span></div>
              </div>
              <ul class="donut-legend">
                <li><i class="legend-confirmed"></i> Confirmed</li>
                <li><i class="legend-checkin"></i> Checked in</li>
                <li><i class="legend-checkout"></i> Checked out</li>
              </ul>
            </div>
            <div class="sales-total">
              <strong>{{ formatMoney(86000) }}</strong>
              <span>Total Sales This Week</span>
            </div>
          </section>

          <section class="analytics-card campaign-card">
            <div class="card-title-row">
              <h2>Campaign Overview</h2>
              <span class="select-button">▦ <span>This Week</span>⌄</span>
            </div>
            <div class="campaign-stats">
              <div><span>Booked</span><strong>290</strong></div>
              <div><span>Visited</span><strong>638</strong></div>
            </div>
            <p class="performance"><strong>Performance</strong><span><b>12+</b> Compared to last week</span></p>
            <div class="line-chart" role="img" aria-label="Weekly campaign performance trend">
              <div class="chart-y-labels"><span>200</span><span>150</span><span>100</span><span>50</span><span>0</span></div>
              <svg viewBox="0 0 700 160" preserveAspectRatio="none" aria-hidden="true">
                <path class="chart-line chart-line-light" d="M8 120 C48 126 78 146 120 137 S190 122 225 116 S285 103 330 96 S390 76 430 67 S483 83 520 105 S574 120 610 108 S668 80 692 66" />
                <path class="chart-line" d="M8 108 C50 116 80 135 120 130 S185 107 225 98 S288 87 330 75 S392 52 430 42 S483 57 520 111 S577 125 610 114 S662 81 692 57" />
              </svg>
              <div class="chart-x-labels"><span>25-Nov</span><span>26-Nov</span><span>27-Nov</span><span>28-Nov</span><span>29-Nov</span><span>30-Nov</span><span>01-Dec</span></div>
            </div>
          </section>

          <section class="analytics-card activity-card">
            <h2>Recent activities</h2>
            <div v-for="(reservation, index) in reservations.slice(0, 3)" :key="reservation.id" class="activity-row">
              <span class="activity-avatar" :class="`avatar-${index + 1}`">{{ reservation.guest.charAt(0) }}</span>
              <span class="activity-copy"><strong>{{ reservation.guest }}</strong><small>{{ reservation.status }} · {{ reservation.id }}</small></span>
              <time>{{ index === 0 ? '16 mins' : `${index + 1} hrs` }}</time>
            </div>
          </section>
          <section class="analytics-card revenue-card">
            <div class="card-title-row"><h2>Revenue Stat</h2><span class="select-button">▦ <span>Weekly</span>⌄</span></div>
            <div class="revenue-value">{{ formatMoney(12480) }} <small><b>↗ 16%</b> from last month</small></div>
            <div class="revenue-bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
          </section>
          <section class="analytics-card bookings-stat-card">
            <div class="card-title-row"><h2>Bookings</h2><div class="period-tabs" aria-label="Monthly view"><span>D</span><span>W</span><span class="selected">M</span><span>Y</span></div></div>
            <div class="bookings-value">{{ formatMoney(20395.5) }} <small>Total Bookings</small></div>
            <p class="bookings-caption">Bookings summary for this month</p>
            <div class="bookings-progress"><span></span></div>
          </section>
        </div>
        <p class="sample-note analytics-note">Dashboard figures are sample data for demonstration.</p>
      </section>

      <div v-else class="dashboard-layout">
        <aside class="reservation-list">
          <div class="list-heading">
            <h1>Reservations</h1>
            <button type="button" class="new-booking" @click="startNewBooking">New</button>
          </div>
          <button
            v-for="reservation in filteredReservations"
            :key="reservation.id"
            type="button"
            class="reservation"
            :class="{ selected: selectedId === reservation.id }"
            @click="selectReservation(reservation)"
          >
            <span class="reservation-topline">
              <strong>{{ reservation.guest }}</strong>
              <span class="status-dot" :class="reservation.status.toLowerCase().replaceAll(' ', '-')"></span>
            </span>
            <span class="reservation-details">
              {{ formatDate(reservation.checkIn) }} · {{ reservation.nights }} nights
            </span>
            <span class="reservation-status">{{ reservation.status }}</span>
          </button>
          <p v-if="!filteredReservations.length" class="empty-list">No reservations found.</p>
          <p class="sample-note">Sample data · session only</p>
        </aside>

        <section class="booking-panel">
          <div class="panel-heading">
            <div>
              <h2>{{ isEditing ? 'Reservation details' : 'New reservation' }}</h2>
              <p v-if="isEditing">{{ booking.id }}</p>
            </div>
            <button type="button" class="text-button" @click="startNewBooking">Clear</button>
          </div>

          <form class="booking-form" @submit.prevent="saveBooking">
            <div class="form-grid">
              <label class="field">
                <span>Guest email</span>
                <input v-model="booking.email" type="email" placeholder="guest@example.com" />
              </label>
              <label class="field">
                <span>Check-in</span>
                <input v-model="booking.checkIn" type="date" />
              </label>
              <label class="field">
                <span>Nights</span>
                <input v-model.number="booking.nights" type="number" min="1" />
              </label>
              <label class="field">
                <span>Check-out</span>
                <input :value="checkOut" type="date" readonly />
              </label>
              <label class="field">
                <span>Rate</span>
                <select v-model="booking.rate">
                  <option>Standard rate</option>
                  <option>Flexible rate</option>
                  <option>Contract rate</option>
                </select>
              </label>
              <label class="field field-wide">
                <span>Special request</span>
                <input v-model="booking.request" placeholder="Optional" />
              </label>
            </div>

            <section v-for="(room, roomIndex) in booking.rooms" :key="roomIndex" class="room-section">
              <div class="room-heading">
                <label class="field room-type">
                  <span>Room {{ roomIndex + 1 }}</span>
                  <select v-model="room.type">
                    <option>Double room</option>
                    <option>Standard room</option>
                    <option>Twin room</option>
                    <option>Family room</option>
                    <option>Suite</option>
                  </select>
                </label>
                <button
                  v-if="booking.rooms.length > 1"
                  type="button"
                  class="text-button"
                  @click="removeRoom(roomIndex)"
                >
                  Remove
                </button>
              </div>

              <div v-for="(guest, guestIndex) in room.guests" :key="guestIndex" class="guest-row">
                <label class="field">
                  <span>First name</span>
                  <input v-model="guest.firstName" placeholder="First name" />
                </label>
                <label class="field">
                  <span>Last name</span>
                  <input v-model="guest.lastName" placeholder="Last name" />
                </label>
                <button
                  v-if="room.guests.length > 1"
                  type="button"
                  class="text-button remove-guest"
                  @click="removeGuest(room, guestIndex)"
                >
                  Remove
                </button>
              </div>
              <button type="button" class="add-link" @click="addGuest(room)">+ Add guest</button>
            </section>

            <div class="form-footer">
              <span v-if="notice" class="save-notice" role="status">{{ notice }}</span>
              <button type="button" class="secondary-button" @click="addRoom">Add room</button>
              <button type="submit" class="save-button">Save reservation</button>
            </div>
          </form>
        </section>
      </div>
    </div>
  </main>
</template>
