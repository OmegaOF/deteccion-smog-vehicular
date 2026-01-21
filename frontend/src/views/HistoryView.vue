<template>
  <div style="padding: 20px">
    <h2>📊 Historial</h2>

    <table border="1" cellpadding="6" style="width: 100%;">
      <thead>
        <tr>
          <th>Imagen</th>
          <th>Nombre</th>
          <th>Clase</th>
          <th>Confianza</th>
          <th>P(smoke)</th>
          <th>Fecha</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="row in rows" :key="row.prediccion_id">
          <td>
            <img
              :src="row.image_url"
              alt="img"
              style="width: 120px; height: auto; border: 1px solid #ccc;"
            />
          </td>
          <td>{{ row.filename }}</td>
          <td>{{ row.clase }}</td>
          <td>{{ row.confianza }}</td>
          <td>{{ row.p_smog }}</td>
          <td>{{ row.fecha }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const rows = ref([]);

onMounted(async () => {
  try {
    const res = await axios.get("http://127.0.0.1:8000/predicciones/");
    rows.value = res.data;
  } catch (err) {
    console.error(err);
    alert("Error cargando historial");
  }
});
</script>
