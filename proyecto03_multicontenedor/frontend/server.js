const express = require("express");
const axios = require("axios");
const app = express();
const PORT = 3000;

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

const API_BASE_URL = "http://api:8000";

app.get("/", async (req, res) => {
  res.send(`<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>Proyecto 03 - Resultados</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 2rem; }
    h1 { margin-bottom: 0.5rem; }
    form { margin-bottom: 1rem; }
    label { display: inline-block; width: 120px; }
    input[type="number"] { padding: 0.25rem; }
    button { padding: 0.25rem 0.75rem; cursor: pointer; }
    table { border-collapse: collapse; margin-top: 1rem; width: 100%; max-width: 600px; }
    th, td { border: 1px solid #ccc; padding: 0.5rem; text-align: center; }
    th { background-color: #f0f0f0; }
  </style>
</head>
<body>
  <h1>Aplicación Multicontenedor - Proyecto 03</h1>
  <p>Contenedor Node.js para visualizar resultados procesados por la API en Python.</p>

  <h2>Ingresar un nuevo valor</h2>
  <form id="value-form">
    <label for="value">Valor entero:</label>
    <input type="number" id="value" name="value" required />
    <button type="submit">Enviar</button>
  </form>

  <h2>Resultados</h2>
  <table>
    <thead>
      <tr>
        <th>ID</th>
        <th>Valor de entrada</th>
        <th>Valor procesado</th>
        <th>Estado</th>
        <th>Fecha de creación</th>
      </tr>
    </thead>
    <tbody id="results-body"></tbody>
  </table>

  <script>
    async function fetchResults() {
      const res = await fetch("/api/results");
      const data = await res.json();
      const tbody = document.getElementById("results-body");
      tbody.innerHTML = "";
      data.forEach(function(row) {
        var tr = document.createElement("tr");
        tr.innerHTML =
          "<td>" + row.id + "</td>" +
          "<td>" + row.input_value + "</td>" +
          "<td>" + (row.processed_value === null ? "-" : row.processed_value) + "</td>" +
          "<td>" + row.status + "</td>" +
          "<td>" + row.created_at + "</td>";
        tbody.appendChild(tr);
      });
    }

    document.getElementById("value-form").addEventListener("submit", async function(e) {
      e.preventDefault();
      const valueInput = document.getElementById("value");
      const value = valueInput.value;
      await fetch("/api/results", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ value: Number(value) })
      });
      valueInput.value = "";
      setTimeout(fetchResults, 1000);
    });

    fetchResults();
    setInterval(fetchResults, 5000);
  </script>
</body>
</html>`);
});

app.get("/api/results", async (req, res) => {
  try {
    const response = await axios.get(API_BASE_URL + "/results");
    res.json(response.data);
  } catch (err) {
    console.error(err.message);
    res.status(500).json({ error: "Error al consultar la API" });
  }
});

app.post("/api/results", async (req, res) => {
  try {
    const value = req.body.value;
    const response = await axios.post(API_BASE_URL + "/results", { value });
    res.json(response.data);
  } catch (err) {
    console.error(err.message);
    res.status(500).json({ error: "Error al enviar datos a la API" });
  }
});

app.listen(PORT, () => {
  console.log("Frontend escuchando en el puerto " + PORT);
});
