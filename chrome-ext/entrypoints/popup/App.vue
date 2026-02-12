<script lang="ts" setup>
import { ref } from 'vue';

const youtubeUrl = ref('');
const bpm = ref<number | null>(null);
const musicalKey = ref('');
const urlError = ref('');

function extractVideoId(raw: string): string | null {
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    return null;
  }

  if (url.protocol !== 'https:' && url.protocol !== 'http:') return null;

  const host = url.hostname.replace(/^www\./, '').replace(/^m\./, '');

  // https://youtube.com/watch?v=VIDEO_ID
  if (host === 'youtube.com' && url.pathname === '/watch') {
    return url.searchParams.get('v') || null;
  }

  // https://youtu.be/VIDEO_ID
  if (host === 'youtu.be') {
    const id = url.pathname.slice(1); // strip leading "/"
    return id || null;
  }

  return null;
}

const keyOptions = [
  { value: '', label: 'Select key...' },
  { value: 'C Major', label: 'C Major' },
  { value: 'C Minor', label: 'C Minor' },
  { value: 'C♯ Major', label: 'C♯ Major' },
  { value: 'C♯ Minor', label: 'C♯ Minor' },
  { value: 'D Major', label: 'D Major' },
  { value: 'D Minor', label: 'D Minor' },
  { value: 'E♭ Major', label: 'E♭ Major' },
  { value: 'E♭ Minor', label: 'E♭ Minor' },
  { value: 'E Major', label: 'E Major' },
  { value: 'E Minor', label: 'E Minor' },
  { value: 'F Major', label: 'F Major' },
  { value: 'F Minor', label: 'F Minor' },
  { value: 'F♯ Major', label: 'F♯ Major' },
  { value: 'F♯ Minor', label: 'F♯ Minor' },
  { value: 'G Major', label: 'G Major' },
  { value: 'G Minor', label: 'G Minor' },
  { value: 'A♭ Major', label: 'A♭ Major' },
  { value: 'A♭ Minor', label: 'A♭ Minor' },
  { value: 'A Major', label: 'A Major' },
  { value: 'A Minor', label: 'A Minor' },
  { value: 'B♭ Major', label: 'B♭ Major' },
  { value: 'B♭ Minor', label: 'B♭ Minor' },
  { value: 'B Major', label: 'B Major' },
  { value: 'B Minor', label: 'B Minor' },
];

function handleConvert() {
  const videoId = extractVideoId(youtubeUrl.value.trim());
  if (!videoId) {
    urlError.value = 'Enter a valid YouTube URL';
    return;
  }
  urlError.value = '';

  console.log('Convert:', {
    videoId,
    bpm: bpm.value,
    key: musicalKey.value,
  });
}
</script>

<template>
  <form @submit.prevent="handleConvert">
    <div class="field-group">
      <label for="youtube-url">YouTube URL</label>
      <input
        id="youtube-url"
        v-model="youtubeUrl"
        type="text"
        placeholder="Paste URL here"
        required
        :class="{ invalid: urlError }"
        @input="urlError = ''"
      />
      <p v-if="urlError" class="error-msg">{{ urlError }}</p>
    </div>
    <div class="field-row">
      <div class="field-group">
        <label for="bpm">BPM</label>
        <input
          id="bpm"
          v-model.number="bpm"
          type="number"
          min="1"
          max="999"
          placeholder="120"
        />
      </div>
      <div class="field-group">
        <label for="musical-key">Key</label>
        <select id="musical-key" v-model="musicalKey">
          <option
            v-for="opt in keyOptions"
            :key="opt.value"
            :value="opt.value"
          >
            {{ opt.label }}
          </option>
        </select>
      </div>
    </div>
    <button type="submit" class="btn-convert">Convert</button>
  </form>
  <div class="footer">
    <a href="https://github.com/avilldaniel" target="_blank">Github: avilldaniel</a>
  </div>
</template>
