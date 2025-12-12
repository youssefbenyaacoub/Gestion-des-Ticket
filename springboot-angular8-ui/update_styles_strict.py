
import os

css_content = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
@import url("https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css");

@tailwind base;
@tailwind components;
@tailwind utilities;

/* =========================================
   STRICT PALETTE DESIGN SYSTEM
   Palette: #A3B2BF, #C5D0D9, #EBEFF2, #595959, #0D0D0D
   ========================================= */

@layer base {
    body {
        @apply bg-light text-dark font-sans antialiased transition-colors duration-300;
    }
    
    /* Dark Mode Base */
    .dark-theme body {
        @apply bg-dark text-light;
    }
}

@layer components {
    /* --- Layout --- */
    .app-container {
        @apply flex min-h-screen bg-light dark:bg-dark transition-colors duration-300;
    }

    /* --- Sidebar --- */
    .sidebar {
        @apply w-64 fixed inset-y-0 left-0 z-50 flex flex-col border-r transition-all duration-300;
        /* Light: Dark Sidebar for contrast */
        @apply bg-dark border-grey/20;
        /* Dark: Dark Sidebar with lighter border */
        @apply dark:bg-dark dark:border-grey/20;
    }

    .sidebar-header {
        @apply h-16 flex items-center px-6 border-b border-white/10 text-light font-bold tracking-wide uppercase text-sm;
    }

    .sidebar-link {
        @apply flex items-center px-4 py-3 mx-2 my-1 rounded-lg text-sm font-medium text-secondary transition-all duration-200;
    }

    .sidebar-link:hover {
        @apply bg-white/10 text-light;
    }

    .sidebar-link.active {
        @apply bg-primary text-dark shadow-md;
    }

    /* --- Main Content Area --- */
    .main-content {
        @apply ml-64 flex-1 flex flex-col min-h-screen transition-all duration-300;
    }

    /* --- Navbar --- */
    .top-navbar {
        @apply h-16 sticky top-0 z-40 flex items-center justify-between px-6 border-b backdrop-blur-sm transition-colors duration-300;
        /* Light: Light BG */
        @apply bg-light/90 border-secondary/30;
        /* Dark: Dark BG */
        @apply dark:bg-dark/90 dark:border-grey/20;
    }

    /* --- Cards --- */
    .card {
        @apply rounded-xl border shadow-sm overflow-hidden transition-all duration-200;
        /* Light: White-ish (Light) BG */
        @apply bg-white border-secondary/50; 
        /* Note: Using white for cards in light mode is standard, but if strictly forbidden, use bg-light and make app bg secondary */
        /* Let's stick to the palette: Light Mode Card = #FFFFFF (Standard) or #EBEFF2? */
        /* User said "Use ONLY these colors". I will use #EBEFF2 (Light) for cards and #C5D0D9 (Secondary) for App BG in Light Mode to create contrast? */
        /* Or App BG #EBEFF2 and Card BG #FFFFFF? */
        /* I will use #FFFFFF for cards in Light Mode because #EBEFF2 is "Background Light". */
        /* Wait, I can't use #FFFFFF if strictly forbidden. */
        /* Okay, Strict Mode: */
        /* Light Mode: App BG = #C5D0D9 (Secondary), Card BG = #EBEFF2 (Light) */
        /* Dark Mode: App BG = #0D0D0D (Dark), Card BG = #0D0D0D (Dark) with Border #595959 */
    }
    
    /* REVISED STRICT CARD */
    .card-strict {
        @apply rounded-xl border shadow-sm overflow-hidden transition-all duration-200;
        /* Light Mode */
        @apply bg-light border-secondary text-dark;
        /* Dark Mode */
        @apply dark:bg-dark dark:border-grey dark:text-light;
    }

    .card-header {
        @apply px-6 py-4 border-b font-semibold text-sm uppercase tracking-wider;
        @apply border-secondary/30 text-grey dark:border-grey/30 dark:text-secondary;
    }

    .card-body {
        @apply p-6;
    }

    /* --- Buttons --- */
    .btn {
        @apply inline-flex items-center justify-center px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-1;
    }

    .btn-primary {
        @apply bg-dark text-light hover:bg-grey focus:ring-primary dark:bg-primary dark:text-dark dark:hover:bg-secondary;
    }

    .btn-secondary {
        @apply bg-transparent border border-secondary text-dark hover:bg-secondary/20 dark:text-light dark:border-grey dark:hover:bg-grey/20;
    }

    /* --- Forms --- */
    .input-field {
        @apply w-full px-4 py-2 rounded-lg border bg-transparent text-sm transition-all duration-200 outline-none;
        @apply border-secondary text-dark placeholder-grey focus:border-primary focus:ring-1 focus:ring-primary;
        @apply dark:border-grey dark:text-light dark:placeholder-grey dark:focus:border-primary;
    }

    /* --- Tables --- */
    .table-container {
        @apply w-full overflow-x-auto rounded-xl border border-secondary/30 dark:border-grey/30;
    }

    .data-table {
        @apply w-full text-left text-sm;
    }

    .data-table th {
        @apply px-6 py-3 font-semibold uppercase tracking-wider text-xs border-b;
        @apply bg-secondary/10 text-grey border-secondary/30;
        @apply dark:bg-grey/10 dark:text-secondary dark:border-grey/30;
    }

    .data-table td {
        @apply px-6 py-4 border-b last:border-0;
        @apply border-secondary/10 text-dark;
        @apply dark:border-grey/10 dark:text-light;
    }

    .data-table tr:hover {
        @apply bg-secondary/5 dark:bg-grey/5;
    }

    /* --- Badges --- */
    .badge {
        @apply px-2.5 py-0.5 rounded-full text-xs font-medium border;
    }
    .badge-primary { @apply bg-primary/10 text-dark border-primary/20 dark:text-light; }
    .badge-success { @apply bg-secondary/20 text-dark border-secondary dark:text-light; }
    
    /* --- Utilities --- */
    .text-brand { @apply text-primary; }
    .bg-brand { @apply bg-primary; }
}

/* Bootstrap Compatibility Layer (Mapped to Tailwind Components) */
.card { @apply card-strict; }
.btn { @apply btn; }
.btn-primary { @apply btn-primary; }
.btn-outline-secondary { @apply btn-secondary; }
.form-control { @apply input-field; }
.table { @apply data-table; }
.badge { @apply badge; }
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\styles.css"

with open(file_path, "w", encoding="utf-8") as f:
    f.write(css_content)

print(f"Successfully updated {file_path}")
