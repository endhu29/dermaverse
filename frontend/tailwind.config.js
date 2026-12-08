/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        cream: '#FBF7F0',
        beige: '#EFE4D4',
        sand: '#E3D3BC',
        sage: '#A9C1AC',
        moss: '#7C9B82',
        forest: '#355C4A',
        ink: '#263A31',
        muted: '#6F7D73',
      },
      fontFamily: {
        display: ['Fraunces', 'Georgia', 'serif'],
        sans: ['DM Sans', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        '4xl': '2rem',
      },
      boxShadow: {
        soft: '0 18px 45px -24px rgba(43, 74, 58, 0.45)',
        card: '0 10px 30px -18px rgba(43, 74, 58, 0.35)',
      },
      keyframes: {
        fadeUp: {
          '0%': { opacity: '0', transform: 'translateY(12px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        slowPulse: {
          '0%, 100%': { transform: 'scale(1)', opacity: '0.65' },
          '50%': { transform: 'scale(1.06)', opacity: '1' },
        },
      },
      animation: {
        'fade-up': 'fadeUp 0.5s ease-out both',
        'slow-pulse': 'slowPulse 5s ease-in-out infinite',
      },
    },
  },
  plugins: [],
};
