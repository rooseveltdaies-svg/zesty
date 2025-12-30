import type { Config } from 'tailwindcss'

const config: Config = {
  darkMode: 'class',
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        zest: '#A7F432',
        'zest-dark': '#8cd12a',
        dim: '#0f172a',
      },
    },
  },
  plugins: [],
}
export default config
.dim {
  background-color: #0f172a;
}