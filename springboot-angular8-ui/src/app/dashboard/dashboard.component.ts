import { Component, OnInit } from '@angular/core';
import { WebService } from '../sevices/web.service';
import { Router } from '@angular/router';
import { Ticket } from '../interface/ticket.interface';

interface DashboardStats {
  totalTickets: number;
  totalUsers: number;
  ticketsByStatus: { [key: string]: number };
  ticketsByPriority: { [key: string]: number };
}

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  stats: DashboardStats = {
    totalTickets: 0,
    totalUsers: 0,
    ticketsByStatus: {},
    ticketsByPriority: {}
  };
  recentTickets: Ticket[] = [];
  isDarkMode: boolean = false;
  currentUser: any = null;

  constructor(private webService: WebService, private router: Router) { }

  ngOnInit() {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      this.currentUser = JSON.parse(userStr);
    }
    
    if (this.isAdmin()) {
      this.loadStats();
      this.loadRecentTickets();
    } else {
        // Redirect non-admins to tickets view
        this.router.navigate(['/tickets']);
    }
  }

  isAdmin(): boolean {
    return this.currentUser && this.currentUser.role === 'ADMIN';
  }

  loadStats() {
    this.webService.getDashboardStats().subscribe(
      (res: any) => {
        this.stats = res.data;
      },
      (error) => {
        console.error('Error fetching stats', error);
      }
    );
  }

  loadRecentTickets() {
    this.webService.searchTickets('', '', '').subscribe(
      (res: any) => {
        if (res && res.data) {
          // Sort by id descending to show newest first
          this.recentTickets = res.data.sort((a: Ticket, b: Ticket) => b.id - a.id).slice(0, 5);
        }
      },
      (error) => {
        console.error('Error fetching recent tickets', error);
      }
    );
  }

  getPriorityClass(priority: string): any {
    switch (priority) {
      case 'URGENT':
        return { icon: 'lucide-alert-octagon', iconBg: 'bg-red-100 text-red-600 dark:bg-red-900/50 dark:text-red-300' };
      case 'HIGH':
        return { icon: 'lucide-chevrons-up', iconBg: 'bg-amber-100 text-amber-600 dark:bg-amber-900/50 dark:text-amber-300' };
      case 'MEDIUM':
        return { icon: 'lucide-chevron-up', iconBg: 'bg-yellow-100 text-yellow-600 dark:bg-yellow-900/50 dark:text-yellow-300' };
      case 'LOW':
      default:
        return { icon: 'lucide-chevron-down', iconBg: 'bg-sky-100 text-sky-600 dark:bg-sky-900/50 dark:text-sky-300' };
    }
  }

  getStatusClass(status: string): string {
    switch (status) {
      case 'NEW': return 'badge-new';
      case 'IN_PROGRESS': return 'badge-progress';
      case 'RESOLVED': return 'badge-resolved';
      case 'CLOSED': return 'badge-resolved';
      default: return 'badge-low';
    }
  }

  toggleTheme() {
    this.isDarkMode = !this.isDarkMode;
    if (this.isDarkMode) {
      document.body.classList.add('dark-theme');
    } else {
      document.body.classList.remove('dark-theme');
    }
  }
}
