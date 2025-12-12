const { fontFamily } = require('tailwindcss/defaultTheme');

/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{html,ts}",
  ],
  darkMode: 'class', // Enable dark mode using a class
  theme: {
    extend: {
      colors: {
        // Strict Color Palette
        'primary': '#A3B2BF',
        'secondary': '#C5D0D9',
        'light': '#EBEFF2',
        'grey': '#595959',
        'dark': '#0D0D0D',
      },
      fontFamily: {
        // Set 'Plus Jakarta Sans' as the default sans-serif font
        sans: ['"Plus Jakarta Sans"', ...fontFamily.sans],
      },
    },
  },
  plugins: [],
};