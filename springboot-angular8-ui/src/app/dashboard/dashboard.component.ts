import { Component, OnInit } from '@angular/core';
import { WebService } from '../sevices/web.service';
import { Router } from '@angular/router';
import { Ticket } from '../interface/ticket.interface';
import { User } from '../interface/user.interface';
import { ChartConfiguration, ChartData, ChartType } from 'chart.js';
import jsPDF from 'jspdf';
import html2canvas from 'html2canvas';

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
  allTickets: Ticket[] = [];
  recentTickets: Ticket[] = [];
  userList: User[] = [];
  isDarkMode: boolean = false;
  currentUser: any = null;
  filterDate: string = '';
  filterUser: string = '';

  avgResolutionTime: string = 'N/A';
  resolvedPercentage: number = 0;

  // Donut Chart
  public donutChartOptions: ChartConfiguration['options'] = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { position: 'right', labels: { usePointStyle: true, font: { family: 'Plus Jakarta Sans' } } }
    }
  };
  public donutChartLabels: string[] = ['Urgent', 'High', 'Medium', 'Low'];
  public donutChartData: ChartData<'doughnut'> = {
    labels: this.donutChartLabels,
    datasets: [
      { data: [0, 0, 0, 0], backgroundColor: ['#ef4444', '#f97316', '#eab308', '#0ea5e9'], borderWidth: 0 }
    ]
  };
  public donutChartType: ChartType = 'doughnut';

  // Area Chart
  public areaChartOptions: ChartConfiguration['options'] = {
    responsive: true,
    maintainAspectRatio: false,
    elements: {
      line: { tension: 0.4 }
    },
    scales: {
        y: { beginAtZero: true, grid: { display: true, color: 'rgba(0,0,0,0.05)' }, ticks: { font: { family: 'Plus Jakarta Sans' } } },
        x: { grid: { display: false }, ticks: { font: { family: 'Plus Jakarta Sans' } } }
    },
    plugins: { legend: { display: false } }
  };
  public areaChartData: ChartData<'line'> = {
    labels: [],
    datasets: [
      { data: [], label: 'Tickets Created', fill: 'origin', backgroundColor: 'rgba(163, 178, 191, 0.2)', borderColor: '#A3B2BF', pointBackgroundColor: '#A3B2BF' }
    ]
  };
  public areaChartType: ChartType = 'line';

  constructor(private webService: WebService, private router: Router) { }

  ngOnInit() {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      this.currentUser = JSON.parse(userStr);
    }
    
    if (this.isAdmin()) {
      this.loadStats();
      this.loadRecentTickets();
      this.getUsers();
    } else {
        // Redirect non-admins to tickets view
        this.router.navigate(['/tickets']);
    }
  }

  isAdmin(): boolean {
    return this.currentUser && this.currentUser.role === 'ADMIN';
  }

  getUsers(): void {
    this.webService.getUsers().subscribe((res: any) => {
      this.userList = res;
    });
  }

  loadStats() {
    // Fetch basic stats
    this.webService.getDashboardStats().subscribe(
      (res: any) => {
        this.stats = res.data;
        this.updateDonutChart();
        this.calculateResolvedPercentage();
      },
      (error) => {
        console.error('Error fetching stats', error);
      }
    );

    // Fetch all tickets for advanced analytics (Area Chart & Avg Resolution)
    this.webService.searchTickets('', '', '').subscribe(
        (res: any) => {
            if (res && res.data) {
                this.allTickets = res.data;
                this.processAdvancedStats(this.allTickets);
                this.recentTickets = this.allTickets.sort((a: Ticket, b: Ticket) => b.id - a.id).slice(0, 5);
            }
        }
    );
  }

  applyFilters() {
      let filteredTickets = [...this.allTickets];

      // Filter by Date
      if (this.filterDate) {
          filteredTickets = filteredTickets.filter(t => {
              if (!t.createdDate) return false;
              try {
                  const ticketDate = new Date(t.createdDate).toISOString().split('T')[0];
                  return ticketDate === this.filterDate;
              } catch (e) { return false; }
          });
      }

      // Filter by User (Assigned To)
      if (this.filterUser) {
          if (this.filterUser === 'Unassigned') {
              filteredTickets = filteredTickets.filter(t => !t.assignedTo);
          } else {
              filteredTickets = filteredTickets.filter(t => t.assignedTo === this.filterUser);
          }
      }

      this.processAdvancedStats(filteredTickets);
      this.recentTickets = filteredTickets.slice(0, 5);
      this.recalculateKPIs(filteredTickets);
  }

  recalculateKPIs(tickets: Ticket[]) {
      // Recalculate stats based on filtered list
      const total = tickets.length;
      const byStatus: {[key: string]: number} = {};
      const byPriority: {[key: string]: number} = {};

      tickets.forEach(t => {
          byStatus[t.status] = (byStatus[t.status] || 0) + 1;
          byPriority[t.priority] = (byPriority[t.priority] || 0) + 1;
      });

      // Update stats object (keeping totalUsers as is since it's not ticket-dependent)
      this.stats = {
          ...this.stats,
          totalTickets: total,
          ticketsByStatus: byStatus,
          ticketsByPriority: byPriority
      };
      
      this.updateDonutChart();
      this.calculateResolvedPercentage();
  }

  exportToPDF() {
      const data = document.getElementById('dashboard-content');
      if (data) {
          html2canvas(data).then(canvas => {
              const imgWidth = 208;
              const pageHeight = 295;
              const imgHeight = canvas.height * imgWidth / canvas.width;
              const heightLeft = imgHeight;

              const contentDataURL = canvas.toDataURL('image/png');
              const pdf = new jsPDF('p', 'mm', 'a4');
              const position = 0;
              pdf.addImage(contentDataURL, 'PNG', 0, position, imgWidth, imgHeight);
              pdf.save('dashboard-export.pdf');
          });
      }
  }

  updateDonutChart() {
      const p = this.stats.ticketsByPriority;
      this.donutChartData = {
          labels: this.donutChartLabels,
          datasets: [{
              data: [
                  p['URGENT'] || 0,
                  p['HIGH'] || 0,
                  p['MEDIUM'] || 0,
                  p['LOW'] || 0
              ],
              backgroundColor: ['#ef4444', '#f97316', '#eab308', '#0ea5e9'],
              borderWidth: 0
          }]
      };
  }

  calculateResolvedPercentage() {
      const total = this.stats.totalTickets;
      if (total === 0) {
          this.resolvedPercentage = 0;
          return;
      }
      const resolved = (this.stats.ticketsByStatus['RESOLVED'] || 0) + (this.stats.ticketsByStatus['CLOSED'] || 0);
      this.resolvedPercentage = Math.round((resolved / total) * 100);
  }

  processAdvancedStats(tickets: Ticket[]) {
      // 1. Avg Resolution Time (Mock calculation based on createdDate vs lastUpdatedDate for resolved tickets)
      // Since we don't have a dedicated 'resolvedDate', we'll use lastUpdatedDate for RESOLVED/CLOSED tickets
      const resolvedTickets = tickets.filter(t => t.status === 'RESOLVED' || t.status === 'CLOSED');
      if (resolvedTickets.length > 0) {
          let totalDurationMs = 0;
          resolvedTickets.forEach(t => {
              const start = new Date(t.createdDate).getTime();
              const end = new Date(t.lastUpdatedDate || t.createdDate).getTime();
              totalDurationMs += (end - start);
          });
          const avgMs = totalDurationMs / resolvedTickets.length;
          const hours = Math.floor(avgMs / (1000 * 60 * 60));
          const days = Math.floor(hours / 24);
          
          if (days > 0) {
              this.avgResolutionTime = `${days}d ${hours % 24}h`;
          } else {
              this.avgResolutionTime = `${hours}h`;
          }
      } else {
          this.avgResolutionTime = 'N/A';
      }

      // 2. Area Chart: Tickets created per day (last 7 days)
      const last7Days = [...Array(7)].map((_, i) => {
          const d = new Date();
          d.setDate(d.getDate() - (6 - i));
          return d.toISOString().split('T')[0]; // YYYY-MM-DD
      });

      const counts = last7Days.map(dateStr => {
          return tickets.filter(t => {
              if (!t.createdDate) return false;
              try {
                  const ticketDate = new Date(t.createdDate);
                  return ticketDate.toISOString().split('T')[0] === dateStr;
              } catch (e) {
                  return false;
              }
          }).length;
      });

      this.areaChartData = {
          labels: last7Days.map(d => d.slice(5)), // MM-DD
          datasets: [{
              data: counts,
              label: 'Tickets Created',
              fill: 'origin',
              backgroundColor: 'rgba(163, 178, 191, 0.2)',
              borderColor: '#A3B2BF',
              pointBackgroundColor: '#A3B2BF',
              tension: 0.4
          }]
      };
  }

  loadRecentTickets() {
    // Deprecated: Logic moved to loadStats to share data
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
