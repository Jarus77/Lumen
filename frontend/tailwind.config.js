/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      // EXACT Flask Design Specifications
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
      fontSize: {
        // Exact Flask typography scale
        '11': '11px',
        '13': '13px',
        '14': '14px',
        '15': '15px',
      },
      // Flask.do EXACT color palette from design specs
      colors: {
        // Primary backgrounds
        'flask-bg': '#0A0A0A',         // Near black (not pure #000)
        'flask-surface': '#1A1A1A',    // Surface
        'flask-elevated': 'rgba(255, 255, 255, 0.05)', // Surface elevated

        // Accent colors (exact from specs)
        'flask-green': '#4ADE80',      // Done tag
        'flask-red': '#FB7185',        // Important tag
        'flask-purple': '#A78BFA',     // Purple tag
        'flask-blue': '#60A5FA',       // Blue tag

        // Text colors
        'flask-text': {
          primary: '#FFFFFF',
          secondary: 'rgba(255, 255, 255, 0.6)',
          muted: 'rgba(255, 255, 255, 0.4)',
        },

        // Canvas specific
        'flask-canvas': {
          dots: 'rgba(255, 255, 255, 0.03)',
          grid: 'rgba(255, 255, 255, 0.05)',
        },

        // Legacy flask colors for backwards compatibility
        flask: {
          blue: '#60A5FA',
          purple: '#A78BFA',
          pink: '#EC4899',
          orange: '#F97316',
          green: '#4ADE80',
          teal: '#14B8A6',
          red: '#FB7185',
        },
        // Gray scale with more depth
        gray: {
          50: '#FAFAFA',
          100: '#F5F5F5',
          200: '#E5E5E5',
          300: '#D4D4D4',
          400: '#A3A3A3',
          500: '#737373',
          600: '#525252',
          700: '#404040',
          750: '#333333', // Custom mid-tone
          800: '#262626',
          850: '#1A1A1A', // Custom darker
          900: '#171717',
          950: '#0A0A0A',
        },
      },
      // Gradient presets for timeline markers and accents
      backgroundImage: {
        'gradient-flask': 'linear-gradient(135deg, #EC4899 0%, #F97316 25%, #10B981 75%, #3B82F6 100%)',
        'gradient-blue-purple': 'linear-gradient(135deg, #3B82F6 0%, #8B5CF6 100%)',
        'gradient-pink-orange': 'linear-gradient(135deg, #EC4899 0%, #F97316 100%)',
        'gradient-green-teal': 'linear-gradient(135deg, #10B981 0%, #14B8A6 100%)',
        'gradient-orange-red': 'linear-gradient(135deg, #F97316 0%, #EF4444 100%)',
        'gradient-purple-pink': 'linear-gradient(135deg, #8B5CF6 0%, #EC4899 100%)',
        'gradient-dark': 'linear-gradient(180deg, #171717 0%, #000000 100%)',
        'gradient-dot-grid': 'radial-gradient(circle, rgba(255, 255, 255, 0.05) 1px, transparent 1px)',
      },
      // Box shadows for depth
      boxShadow: {
        'flask-sm': '0 2px 8px rgba(0, 0, 0, 0.12)',
        'flask-md': '0 4px 16px rgba(0, 0, 0, 0.16)',
        'flask-lg': '0 8px 32px rgba(0, 0, 0, 0.24)',
        'flask-xl': '0 16px 48px rgba(0, 0, 0, 0.32)',
        'flask-glow-blue': '0 0 20px rgba(59, 130, 246, 0.3)',
        'flask-glow-pink': '0 0 20px rgba(236, 72, 153, 0.3)',
        'flask-glow-purple': '0 0 20px rgba(139, 92, 246, 0.3)',
        'flask-card': '0 4px 6px -1px rgba(0, 0, 0, 0.3), 0 2px 4px -1px rgba(0, 0, 0, 0.2)',
        'flask-card-hover': '0 10px 15px -3px rgba(0, 0, 0, 0.4), 0 4px 6px -2px rgba(0, 0, 0, 0.3)',
      },
      // EXACT Flask spacing system (4px base unit)
      spacing: {
        '1': '4px',
        '2': '8px',
        '3': '12px',
        '4': '16px',
        '6': '24px',
        '8': '32px',
        '12': '48px',
      },
      // EXACT Flask border radius from design specs
      borderRadius: {
        'flask-sm': '6px',
        'flask-md': '8px',
        'flask-lg': '12px',
        'flask-xl': '16px',
        'flask-full': '9999px',
      },
      // EXACT Flask animation system from design specs
      transitionDuration: {
        'fast': '150ms',
        'normal': '250ms',
        'slow': '350ms',
        '150': '150ms',
        '250': '250ms',
        '350': '350ms',
      },
      transitionTimingFunction: {
        'flask-out': 'cubic-bezier(0.33, 1, 0.68, 1)',
        'flask-in-out': 'cubic-bezier(0.65, 0, 0.35, 1)',
      },
      // Custom animations
      keyframes: {
        'fade-in': {
          '0%': { opacity: '0', transform: 'translateY(10px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        'fade-in-scale': {
          '0%': { opacity: '0', transform: 'scale(0.95)' },
          '100%': { opacity: '1', transform: 'scale(1)' },
        },
        'slide-in-right': {
          '0%': { opacity: '0', transform: 'translateX(20px)' },
          '100%': { opacity: '1', transform: 'translateX(0)' },
        },
        'slide-in-left': {
          '0%': { opacity: '0', transform: 'translateX(-20px)' },
          '100%': { opacity: '1', transform: 'translateX(0)' },
        },
        'pulse-glow': {
          '0%, 100%': { boxShadow: '0 0 15px rgba(59, 130, 246, 0.3)' },
          '50%': { boxShadow: '0 0 25px rgba(59, 130, 246, 0.5)' },
        },
        'recording-pulse': {
          '0%, 100%': { opacity: '1', transform: 'scale(1)' },
          '50%': { opacity: '0.7', transform: 'scale(1.1)' },
        },
        'playhead-bounce': {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-4px)' },
        },
        'dot-grid-scroll': {
          '0%': { backgroundPosition: '0 0' },
          '100%': { backgroundPosition: '20px 20px' },
        },
        'marker-appear': {
          '0%': { opacity: '0', transform: 'scale(0.5)' },
          '100%': { opacity: '1', transform: 'scale(1)' },
        },
        'comment-connect': {
          '0%': { strokeDashoffset: '1000' },
          '100%': { strokeDashoffset: '0' },
        },
      },
      animation: {
        'fade-in': 'fade-in 0.3s ease-out',
        'fade-in-scale': 'fade-in-scale 0.3s ease-out',
        'slide-in-right': 'slide-in-right 0.3s ease-out',
        'slide-in-left': 'slide-in-left 0.3s ease-out',
        'pulse-glow': 'pulse-glow 2s ease-in-out infinite',
        'recording-pulse': 'recording-pulse 1.5s ease-in-out infinite',
        'playhead-bounce': 'playhead-bounce 0.6s ease-in-out',
        'dot-grid-scroll': 'dot-grid-scroll 20s linear infinite',
        'marker-appear': 'marker-appear 0.4s ease-out',
        'comment-connect': 'comment-connect 1s ease-out forwards',
      },
      // Backdrop blur utilities
      backdropBlur: {
        xs: '2px',
      },
      // Z-index scale for layering
      zIndex: {
        '60': '60',
        '70': '70',
        '80': '80',
        '90': '90',
        '100': '100',
      },
    },
  },
  plugins: [
    // EXACT Flask dot grid from design specs (2px dots, 24px grid)
    function({ addUtilities }) {
      const newUtilities = {
        '.bg-dot-grid': {
          'background-color': '#0A0A0A',
          'background-image': 'radial-gradient(circle, rgba(255, 255, 255, 0.03) 2px, transparent 2px)',
          'background-size': '24px 24px',
          'background-position': '0 0',
        },
        '.bg-dot-grid-dense': {
          'background-image': 'radial-gradient(circle, rgba(255, 255, 255, 0.03) 2px, transparent 2px)',
          'background-size': '12px 12px',
        },
        '.bg-dot-grid-sparse': {
          'background-image': 'radial-gradient(circle, rgba(255, 255, 255, 0.03) 2px, transparent 2px)',
          'background-size': '32px 32px',
        },
      }
      addUtilities(newUtilities)
    },
    // Custom plugin for gradient text
    function({ addUtilities }) {
      const newUtilities = {
        '.text-gradient-flask': {
          'background': 'linear-gradient(135deg, #EC4899 0%, #F97316 50%, #3B82F6 100%)',
          '-webkit-background-clip': 'text',
          '-webkit-text-fill-color': 'transparent',
          'background-clip': 'text',
        },
        '.text-gradient-blue-purple': {
          'background': 'linear-gradient(135deg, #3B82F6 0%, #8B5CF6 100%)',
          '-webkit-background-clip': 'text',
          '-webkit-text-fill-color': 'transparent',
          'background-clip': 'text',
        },
      }
      addUtilities(newUtilities)
    },
  ],
}