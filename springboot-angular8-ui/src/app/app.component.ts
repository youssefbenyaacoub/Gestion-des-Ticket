import { Component, OnInit, Renderer2, Inject, PLATFORM_ID } from '@angular/core';
import { Router } from '@angular/router';
import { isPlatformBrowser } from '@angular/common';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent implements OnInit {
  title = 'springboot-angular8-ui';
  currentUser: any = null;
  isDarkMode = false;
  isDropdownOpen = false;

  constructor(private router: Router, private renderer: Renderer2, @Inject(PLATFORM_ID) private platformId: Object) {}

  ngOnInit() {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      this.currentUser = JSON.parse(userStr);
    }

    // Initialize Theme
    if (isPlatformBrowser(this.platformId)) {
        const savedTheme = localStorage.getItem('theme');
        if (savedTheme === 'dark' || (!savedTheme && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
            this.isDarkMode = true;
            this.renderer.addClass(document.documentElement, 'dark');
            this.renderer.addClass(document.body, 'dark-theme');
        } else {
            this.isDarkMode = false;
            this.renderer.removeClass(document.documentElement, 'dark');
            this.renderer.removeClass(document.body, 'dark-theme');
        }
    }
  }

  toggleDropdown() {
    this.isDropdownOpen = !this.isDropdownOpen;
  }

  toggleTheme() {
    this.isDarkMode = !this.isDarkMode;
    if (this.isDarkMode) {
        this.renderer.addClass(document.documentElement, 'dark');
        this.renderer.addClass(document.body, 'dark-theme');
        localStorage.setItem('theme', 'dark');
    } else {
        this.renderer.removeClass(document.documentElement, 'dark');
        this.renderer.removeClass(document.body, 'dark-theme');
        localStorage.setItem('theme', 'light');
    }
  }

  isLoginPage(): boolean {
    return this.router.url === '/login';
  }

  isAdmin(): boolean {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      const user = JSON.parse(userStr);
      return user.role === 'ADMIN';
    }
    return false;
  }

  getInitials(): string {
      if (this.currentUser && this.currentUser.username) {
          return this.currentUser.username.substring(0, 2).toUpperCase();
      }
      return 'U';
  }

  logout() {
      localStorage.removeItem('user');
      this.currentUser = null;
      this.router.navigate(['/login']);
  }
}
