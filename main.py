<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Cek Banding WhatsApp</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600&family=Poppins:wght@400;500;600&display=swap');

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      background: radial-gradient(circle at top, #0a0a1f, #050510);
      color: #fff;
      font-family: 'Poppins', sans-serif;
      overflow: hidden;
    }

    /* === BACKGROUND ANIMATED DOTS === */
    .bg-dots {
      position: absolute;
      width: 100%;
      height: 100%;
      overflow: hidden;
      z-index: 0;
    }

    .dot {
      position: absolute;
      background: rgba(0, 255, 255, 0.3);
      border-radius: 50%;
      animation: float 10s linear infinite;
    }

    @keyframes float {
      0% { transform: translateY(0) scale(1); opacity: 1; }
      100% { transform: translateY(-100vh) scale(0.5); opacity: 0; }
    }

    /* === CARD === */
    .card {
      position: relative;
      z-index: 10;
      width: 90%;
      max-width: 420px;
      background: rgba(20, 20, 40, 0.7);
      backdrop-filter: blur(16px);
      border-radius: 20px;
      padding: 35px 30px;
      text-align: center;
      border: 1px solid rgba(0, 255, 255, 0.3);
      box-shadow: 0 0 30px rgba(0, 255, 255, 0.2);
      transition: all 0.4s ease;
    }

    .card:hover {
      box-shadow: 0 0 45px rgba(0, 255, 255, 0.4);
      transform: scale(1.02);
    }

    h1 {
      font-family: "Orbitron", sans-serif;
      font-size: 1.8rem;
      margin-bottom: 10px;
      background: linear-gradient(90deg, #00e1ff, #b700ff);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      letter-spacing: 1px;
      text-shadow: 0 0 10px rgba(0, 255, 255, 0.3);
    }

    p {
      font-size: 0.9rem;
      color: #ccc;
      margin-bottom: 25px;
    }

    input {
      width: 100%;
      padding: 12px;
      border-radius: 10px;
      border: none;
      outline: none;
      background: rgba(255, 255, 255, 0.08);
      color: #fff;
      font-size: 15px;
      text-align: center;
      transition: 0.3s ease;
    }

    input:focus {
      background: rgba(255, 255, 255, 0.15);
      box-shadow: 0 0 12px #00e1ff;
    }

    button {
      width: 100%;
      padding: 12px;
      margin-top: 18px;
      border: none;
      border-radius: 10px;
      background: linear-gradient(90deg, #00e1ff, #b700ff);
      color: #fff;
      font-weight: 600;
      font-size: 15px;
      cursor: pointer;
      transition: all 0.3s ease;
      box-shadow: 0 0 15px rgba(0, 255, 255, 0.3);
    }

    button:hover {
      transform: translateY(-2px);
      box-shadow: 0 0 25px rgba(183, 0, 255, 0.5);
    }

    .hasil-box {
      background: rgba(255, 255, 255, 0.05);
      border-radius: 10px;
      padding: 15px;
      margin-top: 20px;
      text-align: left;
      min-height: 80px;
      font-size: 14px;
      color: #c8f7ff;
      border: 1px solid rgba(0, 255, 255, 0.15);
      transition: all 0.3s ease;
    }

    .success {
      color: #00ffc8;
      font-weight: 500;
    }

    .error {
      color: #ff6b6b;
      font-weight: 500;
    }

    .loader {
      margin: 12px auto;
      border: 3px solid rgba(255, 255, 255, 0.15);
      border-top: 3px solid #00e1ff;
      border-radius: 50%;
      width: 28px;
      height: 28px;
      animation: spin 0.8s linear infinite;
    }

    @keyframes spin {
      to { transform: rotate(360deg); }
    }

    footer {
      margin-top: 25px;
      font-size: 12px;
      color: #888;
      text-align: center;
      opacity: 0.7;
    }
  </style>
</head>
<body>
  <div class="bg-dots" id="bg"></div>

  <div class="card">
    <h1>⚡ BANDING WA BY TOYIB ⚡</h1>
    <p>Masukkan nomor WhatsApp kamu (contoh: <b>6281234567890</b>)</p>

    <input id="nomor" type="text" placeholder="Masukkan nomor..." />
    <button onclick="cekNomor()">Cek Sekarang</button>

    <div class="hasil-box" id="hasil">Hasil akan muncul di sini...</div>

    <footer>© 2025 Web Private • API Banding • By Toyib</footer>
  </div>

  <script>
    // Buat background titik animasi acak
    const bg = document.getElementById("bg");
    for (let i = 0; i < 25; i++) {
      const dot = document.createElement("div");
      const size = Math.random() * 6 + 2;
      dot.className = "dot";
      dot.style.width = `${size}px`;
      dot.style.height = `${size}px`;
      dot.style.left = `${Math.random() * 100}%`;
      dot.style.top = `${Math.random() * 100}%`;
      dot.style.animationDuration = `${6 + Math.random() * 6}s`;
      bg.appendChild(dot);
    }

    // === FUNGSI CEK NOMOR ===
    async function cekNomor() {
      const nomor = document.getElementById("nomor").value.trim();
      const hasil = document.getElementById("hasil");

      if (!nomor) {
        hasil.innerHTML = `<div class="error">⚠️ Masukkan nomor terlebih dahulu.</div>`;
        return;
      }

      hasil.innerHTML = `<div class="loader"></div><div style="text-align:center;">Memeriksa nomor...</div>`;

      try {
        const res = await fetch(`https://web-privatev1.vercel.app/api/banding?nomor=${encodeURIComponent(nomor)}&apikey=totoy`);
        const data = await res.json();

        if (data.success) {
          hasil.innerHTML = `
            <div class="success">
              ✅ <b>Nomor Valid</b><br><br>
              📱 Nomor: ${data.nomor}<br>
              👤 Akun: ${data.usedAccount}<br>
              💬 Pesan: ${data.message}<br>
              🆔 ID: ${data.messageId}
            </div>`;
        } else {
          hasil.innerHTML = `
            <div class="error">
              ❌ <b>Gagal:</b> ${data.error || "Terjadi kesalahan tidak diketahui."}
            </div>`;
        }
      } catch (err) {
        hasil.innerHTML = `
          <div class="error">
            ❌ <b>Terjadi kesalahan koneksi.</b><br>Pastikan server API aktif & CORS diizinkan.
          </div>`;
      }
    }
  </script>
</body>
</html>
