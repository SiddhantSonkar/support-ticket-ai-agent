# Invictus Solution Website

## Overview

This is a corporate website for Invictus Solution, an industrial solutions company specializing in plant maintenance, manpower supply, automation, and project management services. The application is built as a modern, single-page application using React with TypeScript on the frontend and Express on the backend, following a monorepo structure with shared schemas.

The website showcases the company's services, case studies (particularly AI vision and automation projects), and provides contact functionality. It features a modern design system inspired by companies like Shopify and HubSpot, with bold yellow (#FDB913) as the primary brand color contrasted against black and white.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture

**Framework & Build Tool**
- React 18+ with TypeScript using Vite as the build tool and development server
- Client-side routing implemented with Wouter (lightweight alternative to React Router)
- No server-side rendering (SSR) - pure client-side application (rsc: false in components.json)

**UI Component System**
- Shadcn/ui component library (New York style variant) with Radix UI primitives
- Tailwind CSS for styling with custom design tokens
- Component path aliases configured: `@/components`, `@/lib`, `@/hooks`, `@/ui`
- Custom theme system supporting dark/light modes with CSS variables

**State Management**
- TanStack Query (React Query) v5 for server state management and API caching
- React Hook Form with Zod resolvers for form validation
- Context API for theme management (ThemeProvider)

**Design System**
- Color palette centered around primary yellow (#FDB913), black, and white
- Typography using Inter/Poppins fonts (loaded from Google Fonts)
- Responsive breakpoint at 768px (mobile vs desktop)
- Spacing system based on Tailwind's standard scale (4, 6, 8, 12, 16, 20, 24)
- Custom hover and active states using elevation utilities (hover-elevate, active-elevate-2)

### Backend Architecture

**Server Framework**
- Express.js with TypeScript running on Node.js
- ESM module system (type: "module" in package.json)
- Development server with hot module replacement via Vite middleware
- Custom request logging middleware tracking API response times

**API Structure**
- RESTful API routes prefixed with `/api`
- Routes registered through a central `registerRoutes` function
- HTTP server created using Node's built-in `http` module for WebSocket compatibility

**Data Layer Abstraction**
- Storage interface pattern (IStorage) allowing swappable implementations
- Currently using in-memory storage (MemStorage) with Map-based data structures
- Designed to support database migration without changing business logic

**Development Tools**
- TSX for TypeScript execution in development
- ESBuild for production bundling (server code)
- Vite for client bundling with React plugin
- Type checking via TypeScript compiler (tsc)

### Database Design

**Schema Definition**
- Drizzle ORM configured for PostgreSQL dialect
- Schema definitions in shared TypeScript files using Drizzle's table builders
- Zod integration via drizzle-zod for runtime validation
- Migration files generated in `/migrations` directory

**Current Tables**
1. `users` - User authentication with UUID primary keys, username (unique), and password
2. `contact_submissions` - Contact form data with name, email, phone, company, and message fields

**Database Provider**
- Configured for Neon serverless PostgreSQL (@neondatabase/serverless)
- Connection string via DATABASE_URL environment variable
- Ready for deployment with connection pooling support

### Key Features & Pages

**Routing Structure**
- Home (`/`) - Hero section, services overview, footer
- Case Studies (`/case-studies`) - Grid of AI/automation project showcases
- Case Study Detail (`/case-study/:id`) - Individual project deep-dives with challenge/solution/impact format
- About (`/about`) - Company information, values, team
- Contact (`/contact`) - Contact form with validation
- 404 handling for unknown routes

**Reusable Components**
- Navbar - Fixed position with scroll effects, responsive mobile menu
- Footer - Multi-column layout with contact info and quick links
- FloatingToolbar - Fixed social media sidebar with Instagram, LinkedIn, YouTube, and chatbot links
- HeroSection - Full viewport hero with video background and CTA
- ServicesSection - Service cards showcasing four main offerings

**Form Handling**
- Contact form with client-side validation
- Toast notifications for user feedback
- Form state managed by React Hook Form

## External Dependencies

### Third-Party Services
- **Google Fonts** - Typography (Inter, Poppins, Architects Daughter, DM Sans, Fira Code, Geist Mono)
- **Google Drive** - Video hosting for case study demonstration videos
- **Social Media Integration** - Links to Instagram, LinkedIn, YouTube channels

### Database & Infrastructure
- **Neon Database** - Serverless PostgreSQL provider
- **Drizzle ORM** - Type-safe database toolkit and query builder
- **PostgreSQL** - Primary database (via Neon serverless)

### UI & Component Libraries
- **Radix UI** - Unstyled, accessible component primitives (20+ components including Dialog, Dropdown, Tooltip, etc.)
- **Shadcn/ui** - Pre-styled component collection built on Radix
- **Lucide React** - Icon library
- **React Icons** - Additional icons (specifically social media: SiInstagram, FaLinkedIn, SiYoutube)
- **Embla Carousel** - Carousel/slider functionality

### Developer Tools & Build
- **Vite** - Build tool and dev server with HMR
- **Replit Plugins** - Runtime error overlay, cartographer, dev banner (development only)
- **PostCSS** - CSS processing with Tailwind and Autoprefixer
- **TypeScript** - Type safety across the stack

### Utilities & Validation
- **Zod** - Schema validation
- **clsx & tailwind-merge** - Conditional className utilities
- **class-variance-authority (CVA)** - Component variant styling
- **date-fns** - Date manipulation

### Media Assets
- Stock images stored in `attached_assets/stock_images/`
- Company logos stored in `public/Logos/`
- Video files (.mp4) for backgrounds and case study demonstrations
- Generated brand assets (Invictus_Dark.png logo)