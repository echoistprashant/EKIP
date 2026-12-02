/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./app/ui/dashboard_html.py"],
  theme: {
    extend: {
      fontFamily: {
        serif: ['"Newsreader"', "Georgia", "serif"],
        sans: ['"Plus Jakarta Sans"', "system-ui", "sans-serif"],
        mono: ['"JetBrains Mono"', "monospace"],
      },
      colors: {
        brand: {
          50: "#F2F6F3",
          100: "#DFEAE2",
          200: "#BFD6C6",
          500: "#2D6A4F",
          600: "#1B4332",
          700: "#133126",
        },
        heritage: {
          ivory: "#FAF7F2",
          parchment: "#F3EDE2",
          card: "#FFFDF9",
          sand: "#E4DDD0",
          ink: "#1C1917",
          muted: "#57534E",
          brass: "#8C6520",
          gold: "#C8A253",
          cream: "#FBF6EA",
        },
      },
    },
  },
  plugins: [],
};
