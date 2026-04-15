const express = require("express");
const app = express();

let clients = [];

app.get("/api/cdc-stream", (req, res) => {
  res.setHeader("Content-Type", "text/event-stream");

  clients.push(res);

  req.on("close", () => {
    clients = clients.filter(c => c !== res);
  });
});

function sendEvent(data) {
  clients.forEach(client => {
    client.write(`data: ${JSON.stringify(data)}\n\n`);
  });
}

// Dummy event every 5 sec
setInterval(() => {
  sendEvent({
    table: "products",
    operation: "UPDATE",
    timestamp: new Date().toISOString()
  });
}, 5000);

app.listen(8000, () => console.log("API running"));