<script lang="ts" setup>
import { ref } from 'vue';

const youtubeUrl = ref('');
const bpm = ref<number | null>(null);
const musicalKey = ref('');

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
  console.log('Convert:', {
    url: youtubeUrl.value,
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
      />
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
