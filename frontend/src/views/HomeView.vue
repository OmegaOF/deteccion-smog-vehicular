<template>
  <div style="padding: 20px">
    <h2>🚗 Detector de Smog</h2>

    <input type="file" @change="onFile" />
    <button @click="send" :disabled="!file" style="margin-left: 10px;">
      Analizar
    </button>

    <div v-if="result" style="margin-top: 20px">
      <hr />
      <p><b>Archivo:</b> {{ result.filename }}</p>
      <p><b>Resultado:</b> {{ result.result }}</p>
      <p><b>Confianza:</b> {{ result.confidence }}</p>
      <p><b>P(smoke):</b> {{ result.p_smog }}</p>
      <p><b>Ruta:</b> {{ result.saved_path }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import axios from "axios";

const file = ref(null);
const result = ref(null);

function onFile(e) {
  file.value = e.target.files[0];
}

async function send() {
  try {
    const form = new FormData();
    form.append("file", file.value);

    const res = await axios.post("http://127.0.0.1:8000/predict", form);
    result.value = res.data;
  } catch (err) {
    console.error(err);
    alert("Error enviando imagen (revisa backend / CORS)");
  }
}
</script>
