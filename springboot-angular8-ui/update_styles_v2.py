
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
        @apply bg-light text-grey font-sans antialiased transition-colors duration-300;
    }
    
    /* Dark Mode Base */
    .dark body {
        @apply bg-dark text-light;
    }

    h1, h2, h3, h4, h5, h6 {
        @apply font-bold tracking-tight text-dark dark:text-light;
    }
}

@layer components {
    /* --- Layout --- */
    .app-container {
        @apply flex min-h-screen bg-light dark:bg-dark transition-colors duration-300;
    }

    /* --- Sidebar --- */
    .sidebar {
        @apply w-64 fixed inset-y-0 left-0 z-50 flex flex-col transition-all duration-300;
        @apply bg-dark text-light/80; /* Always dark as per req */
    }

    .sidebar-header {
        @apply h-20 flex items-center px-6 border-b border-white/10 text-white font-bold tracking-wide text-lg;
    }

    .sidebar-nav {
        @apply flex-1 py-6 overflow-y-auto;
    }

    .sidebar-link {
        @apply flex items-center px-6 py-3 mx-0 text-sm font-medium transition-all duration-200 border-l-4 border-transparent;
        @apply text-light/70 hover:text-white hover:bg-white/5;
    }

    .sidebar-link:hover {
        @apply text-primary; /* Hover -> #A3B2BF */
    }

    .sidebar-link.active {
        @apply border-primary text-white bg-white/5 font-bold; /* Active -> slight left border accent + bold text */
    }

    .sidebar-footer {
        @apply p-4 border-t border-white/10;
    }

    /* --- Main Content Area --- */
    .main-content {
        @apply ml-64 flex-1 flex flex-col min-h-screen transition-all duration-300;
    }

    /* --- Navbar --- */
    .top-navbar {
        @apply h-20 sticky top-0 z-40 flex items-center justify-between px-8 transition-colors duration-300;
        @apply bg-light/95 backdrop-blur-sm shadow-sm; /* Light Mode: #EBEFF2 */
        @apply dark:bg-dark/95 dark:border-b dark:border-grey/20;
    }

    /* --- Cards --- */
    .card {
        @apply rounded-xl shadow-sm overflow-hidden transition-all duration-200;
        /* Light Mode: White or #C5D0D9. Using White for standard cards for contrast against #EBEFF2 bg */
        @apply bg-white border border-secondary/30; 
        /* Dark Mode: #595959 (Grey) or #1a1a1a? User said "Cards: #595959" */
        @apply dark:bg-[#1a1a1a] dark:border-grey/30 dark:text-light;
    }
    
    .card-kpi {
        @apply rounded-xl shadow-sm p-6 transition-all duration-200;
        @apply bg-secondary text-dark; /* User said: Background: secondary (#C5D0D9) */
        @apply dark:bg-grey dark:text-light;
    }

    .card-header {
        @apply px-6 py-4 border-b font-semibold text-sm uppercase tracking-wider;
        @apply border-secondary/30 text-dark dark:border-grey/30 dark:text-light;
    }

    .card-body {
        @apply p-6;
    }

    /* --- Buttons --- */
    .btn {
        @apply inline-flex items-center justify-center px-5 py-2.5 rounded-lg text-sm font-semibold transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-1 shadow-sm;
    }

    .btn-primary {
        @apply bg-primary text-dark hover:brightness-110 focus:ring-primary;
        @apply dark:text-dark; /* Ensure contrast */
    }

    .btn-secondary {
        @apply bg-secondary text-dark hover:brightness-105 focus:ring-secondary;
    }
    
    .btn-danger {
        @apply bg-red-500 text-white hover:bg-red-600 focus:ring-red-500;
    }
    
    .btn-ghost {
        @apply bg-transparent text-grey hover:bg-grey/10 dark:text-light dark:hover:bg-white/10 shadow-none;
    }

    /* --- Forms --- */
    .input-field {
        @apply w-full px-4 py-2.5 rounded-lg border bg-transparent text-sm transition-all duration-200 outline-none;
        @apply border-secondary text-dark placeholder-grey/70 focus:border-primary focus:ring-1 focus:ring-primary;
        @apply dark:border-grey dark:text-light dark:placeholder-grey/50 dark:focus:border-primary;
    }

    /* --- Tables --- */
    .table-container {
        @apply w-full overflow-x-auto rounded-xl border border-secondary/30 dark:border-grey/30 bg-white dark:bg-[#1a1a1a];
    }

    .data-table {
        @apply w-full text-left text-sm;
    }

    .data-table th {
        @apply px-6 py-4 font-semibold uppercase tracking-wider text-xs border-b;
        @apply bg-light text-grey border-secondary/30;
        @apply dark:bg-dark dark:text-secondary dark:border-grey/30;
    }

    .data-table td {
        @apply px-6 py-4 border-b last:border-0;
        @apply border-secondary/10 text-dark;
        @apply dark:border-grey/10 dark:text-light;
    }

    .data-table tr:hover {
        @apply bg-light/50 dark:bg-white/5;
    }

    /* --- Badges --- */
    .badge {
        @apply px-3 py-1 rounded-full text-xs font-bold border shadow-sm;
    }
    .badge-urgent { @apply bg-dark text-white border-dark dark:bg-red-900/50 dark:text-red-200 dark:border-red-800; }
    .badge-medium { @apply bg-primary text-dark border-primary; }
    .badge-low { @apply bg-secondary text-dark border-secondary; }
    
    .badge-new { @apply bg-grey text-white border-grey; }
    .badge-progress { @apply bg-primary text-dark border-primary; }
    .badge-resolved { @apply bg-dark text-white border-dark dark:bg-green-900/50 dark:text-green-200 dark:border-green-800; }
    
    /* --- Utilities --- */
    .text-brand { @apply text-primary; }
    .bg-brand { @apply bg-primary; }
}

/* Bootstrap Compatibility Layer (Mapped to Tailwind Components) */
.btn-outline-secondary { @apply btn-secondary; }
.form-control { @apply input-field; }
.table { @apply data-table; }
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\styles.css"

with open(file_path, "w", encoding="utf-8") as f:
    f.write(css_content)

print(f"Successfully updated {file_path}")
