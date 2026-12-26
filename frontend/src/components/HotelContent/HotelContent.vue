<script setup>
import { computed, ref, watch } from 'vue'

const roomDialog = ref(null)
const selectedRoom = ref(null)
const selectedImage = ref('')
const checkIn = ref('')
const checkOut = ref('')
const adults = ref('1')
const children = ref('0')
const availabilityMessage = ref('')

const today = computed(() => {
  const date = new Date()
  const localDate = new Date(date.getTime() - date.getTimezoneOffset() * 60_000)
  return localDate.toISOString().slice(0, 10)
})

const checkOutMin = computed(() => {
  if (!checkIn.value) return today.value
  const [year, month, day] = checkIn.value.split('-').map(Number)
  return new Date(Date.UTC(year, month - 1, day + 1)).toISOString().slice(0, 10)
})

watch(checkIn, () => {
  if (checkOut.value && checkOut.value < checkOutMin.value) checkOut.value = ''
})

const rooms = [
  {
    name: 'Deluxe Room',
    tagline: 'Comfort meets simplicity',
    image: 'https://images.unsplash.com/photo-1611892440504-42a792e24d32?w=900',
    imageAlt: 'Deluxe hotel room',
    gallery: [
      { src: 'https://images.unsplash.com/photo-1611892440504-42a792e24d32?w=1400', alt: 'Deluxe room with a neatly made bed' },
      { src: 'https://images.unsplash.com/photo-1616594039964-ae9021a400a0?w=900', alt: 'Deluxe room interior and furnishings' },
      { src: 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=900', alt: 'Deluxe room seating and bed area' },
    ],
    description:
      'A relaxing room with a comfortable sleeping area and space to unwind after exploring Asella.',
    guests: 'Up to 2 guests',
    children: 'Up to 1 child',
    bed: 'One double bed',
    amenities: ['Wi-Fi', 'Private bathroom', 'Air conditioning', 'Room service'],
  },
  {
    name: 'Executive Suite',
    tagline: 'Space to relax',
    image: 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=900',
    imageAlt: 'Hotel suite',
    gallery: [
      { src: 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=1400', alt: 'Executive suite with a spacious bed area' },
      { src: 'https://images.unsplash.com/photo-1611892440504-42a792e24d32?w=900', alt: 'Executive suite bedroom interior' },
      { src: 'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=900', alt: 'Suite lounge and interior details' },
    ],
    description:
      'A spacious suite with separate areas to rest and relax, suited to longer stays or extra room to spread out.',
    guests: 'Up to 2 guests',
    children: 'Up to 2 children',
    bed: 'One king bed',
    amenities: ['Wi-Fi', 'Private bathroom', 'Lounge area', 'Air conditioning'],
  },
  {
    name: 'Standard Room',
    tagline: 'Everything you need',
    image: 'https://images.unsplash.com/photo-1616594039964-ae9021a400a0?w=900',
    imageAlt: 'Standard hotel room',
    gallery: [
      { src: 'https://images.unsplash.com/photo-1616594039964-ae9021a400a0?w=1400', alt: 'Standard room with a comfortable bed' },
      { src: 'https://images.unsplash.com/photo-1611892440504-42a792e24d32?w=900', alt: 'Standard room bedroom interior' },
      { src: 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=900', alt: 'Standard room furnishings and bed area' },
    ],
    description:
      'A welcoming, practical room with the essentials for a comfortable overnight stay.',
    guests: 'Up to 2 guests',
    children: 'Up to 1 child',
    bed: 'One double or twin beds',
    amenities: ['Wi-Fi', 'Private bathroom', 'Work desk', 'Daily housekeeping'],
  },
]

function openRoom(room) {
  selectedRoom.value = room
  selectedImage.value = room.gallery[0].src
  checkIn.value = ''
  checkOut.value = ''
  adults.value = '1'
  children.value = '0'
  availabilityMessage.value = ''
  roomDialog.value?.showModal()
}

function closeRoom() {
  roomDialog.value?.close()
}

function checkAvailability() {
  availabilityMessage.value =
    'Your dates are selected. Please contact the hotel to confirm availability and room rates.'
}
</script>

<template>
  <section class="image-section">
    <img
      src="https://images.unsplash.com/photo-1566073771259-6a8506099945?w=1800"
      alt="Hotel swimming pool"
    />
    <div class="image-caption">
      <span>01 / THE SOLJAM EXPERIENCE</span>
      <span>A place to feel at home.</span>
    </div>
  </section>

  <section id="about" class="content-section">
    <span class="section-label">01 — ABOUT US</span>
    <h2>
      More than a hotel.<br />
      <span class="muted">A place to belong.</span>
    </h2>
    <p>
      Soljam Hotel brings together comfort, thoughtful hospitality, and a
      welcoming atmosphere in Asella, Ethiopia. Whether visiting for business
      or leisure, your experience matters to us.
    </p>
  </section>

  <section id="rooms" class="rooms-section">
    <div class="section-heading">
      <div>
        <span class="section-label">02 — ACCOMMODATION</span>
        <h2>Find your <span class="muted">space.</span></h2>
      </div>
      <a href="#booking" class="secondary-button">Book a Room ↗</a>
    </div>

    <div class="room-grid">
      <article v-for="room in rooms" :key="room.name" class="room-card">
        <img :src="room.image" :alt="room.imageAlt" />
        <div class="room-info">
          <h3>{{ room.name }}</h3>
          <span>{{ room.tagline }} ↗</span>
          <button class="room-link" type="button" @click="openRoom(room)">View Room</button>
        </div>
      </article>
    </div>
  </section>

  <dialog
    ref="roomDialog"
    class="room-dialog"
    aria-labelledby="room-dialog-title"
    @close="selectedRoom = null"
  >
    <template v-if="selectedRoom">
      <button class="room-dialog-close" type="button" aria-label="Close room details" @click="closeRoom">
        ×
      </button>
      <div class="room-dialog-gallery">
        <img class="room-dialog-image" :src="selectedImage" :alt="selectedRoom.name" />
        <div class="room-gallery-thumbnails" aria-label="More room photos">
          <button
            v-for="photo in selectedRoom.gallery"
            :key="photo.src"
            class="room-gallery-thumbnail"
            :class="{ active: selectedImage === photo.src }"
            type="button"
            :aria-label="`Show photo: ${photo.alt}`"
            :aria-pressed="selectedImage === photo.src"
            @click="selectedImage = photo.src"
          >
            <img :src="photo.src" :alt="photo.alt" />
          </button>
        </div>
      </div>

      <div class="room-dialog-lower">
        <div class="room-dialog-content">
          <span class="section-label">ROOM DETAILS</span>
          <h2 id="room-dialog-title">{{ selectedRoom.name }}</h2>
          <p class="room-capacity">{{ selectedRoom.guests }} · {{ selectedRoom.children }} · {{ selectedRoom.bed }}</p>
          <p class="room-description">{{ selectedRoom.description }}</p>
          <h3>Details</h3>
          <dl class="room-facts">
            <div>
              <dt>Adults</dt>
              <dd>{{ selectedRoom.guests }}</dd>
            </div>
            <div>
              <dt>Children</dt>
              <dd>{{ selectedRoom.children }}</dd>
            </div>
            <div>
              <dt>Amenities</dt>
              <dd>{{ selectedRoom.amenities.join(', ') }}</dd>
            </div>
            <div>
              <dt>Bed type</dt>
              <dd>{{ selectedRoom.bed }}</dd>
            </div>
            <div>
              <dt>Category</dt>
              <dd>Rooms</dd>
            </div>
          </dl>
          <p class="room-detail-note">
            Room photos and details are samples. Confirm amenities, availability, and rates with the hotel.
          </p>
        </div>

        <form class="room-booking-form" @submit.prevent="checkAvailability">
          <h3>Book Now</h3>
          <p>Required fields are followed by *</p>

          <label class="room-booking-field">
            <span>Check-in date *</span>
            <input v-model="checkIn" type="date" name="checkIn" :min="today" required />
          </label>

          <label class="room-booking-field">
            <span>Check-out date *</span>
            <input v-model="checkOut" type="date" name="checkOut" :min="checkOutMin" required />
          </label>

          <label class="room-booking-field">
            <span>Adults</span>
            <select v-model="adults" name="adults">
              <option v-for="count in 6" :key="count" :value="String(count)">{{ count }}</option>
            </select>
          </label>

          <label class="room-booking-field">
            <span>Children</span>
            <select v-model="children" name="children">
              <option v-for="count in 7" :key="count - 1" :value="String(count - 1)">
                {{ count - 1 }}
              </option>
            </select>
          </label>

          <button class="search-button" type="submit">Check Availability</button>
          <p v-if="availabilityMessage" class="room-availability-message" role="status">
            {{ availabilityMessage }}
          </p>
        </form>
      </div>
    </template>
  </dialog>

  <section id="experience" class="experience-section">
    <span class="section-label">04 — THE EXPERIENCE</span>
    <h2>
      Arrive as a guest.<br />
      <span class="accent">Leave with memories.</span>
    </h2>
    <a href="#booking" class="primary-button">Plan Your Stay ↗</a>
  </section>

  <section id="blog" class="blog-section">
    <div class="section-heading">
      <div>
        <span class="section-label">05 — FROM THE JOURNAL</span>
        <h2>Notes for your <span class="muted">next stay.</span></h2>
      </div>
    </div>

    <div class="blog-grid">
      <article class="blog-card">
        <span class="blog-category">TRAVEL</span>
        <h3>A slower way to travel</h3>
        <p>Make room in your itinerary to unwind, settle in, and enjoy the journey.</p>
        <a href="#booking" class="blog-link">Plan a stay <span aria-hidden="true">↗</span></a>
      </article>

      <article class="blog-card">
        <span class="blog-category">COMFORT</span>
        <h3>Small details, better stays</h3>
        <p>Thoughtful comforts can make it easier to feel at home while away.</p>
        <a href="#rooms" class="blog-link">Explore rooms <span aria-hidden="true">↗</span></a>
      </article>

      <article class="blog-card">
        <span class="blog-category">PLANNING</span>
        <h3>Getting ready for a getaway</h3>
        <p>A few simple plans can help you make the most of your time away.</p>
        <a href="#booking" class="blog-link">Start planning <span aria-hidden="true">↗</span></a>
      </article>
    </div>
  </section>

  <section class="booking-section">
    <span class="section-label">06 — RESERVATIONS</span>
    <h2>Let's make it <span class="muted">happen.</span></h2>
    <p>Ready for your next stay in Asella?</p>
    <a href="#contact" class="primary-button">Contact the Hotel ↗</a>
  </section>
</template>
