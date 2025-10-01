/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        space: {
          900: "#0b1020",
          700: "#111936",
          500: "#1f2a44"
        }
      }
    }
  },
  plugins: []
}

