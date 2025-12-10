
import os

html_content = """<div class="space-y-8">
    <!-- Section 1: Page Title + Filters -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
            <h1 class="text-2xl font-bold text-dark dark:text-light">Dashboard</h1>
            <p class="text-sm text-grey">Overview of project statistics and activity.</p>
        </div>
        <div class="flex items-center gap-3">
            <div class="relative">
                <input type="date" class="input-field py-2 text-xs w-auto">
            </div>
            <button class="btn btn-secondary py-2 text-xs">
                <i class="bi bi-filter me-2"></i> Filters
            </button>
            <button class="btn btn-primary py-2 text-xs">
                <i class="bi bi-download me-2"></i> Export
            </button>
        </div>
    </div>

    <!-- Section 2: KPI / Stats Cards -->
    <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6" *ngIf="isAdmin()">
        <!-- Total Tickets -->
        <div class="card-kpi relative overflow-hidden group">
            <div class="flex justify-between items-start z-10 relative">
                <div>
                    <p class="text-xs font-bold uppercase tracking-wider text-grey mb-1">Total Tickets</p>
                    <h2 class="text-3xl font-bold text-dark">{{stats.totalTickets}}</h2>
                </div>
                <div class="p-2 bg-dark/5 rounded-lg text-dark">
                    <i class="bi bi-ticket-detailed-fill text-lg"></i>
                </div>
            </div>
            <div class="mt-4 flex items-center text-xs text-grey">
                <span class="text-green-600 font-bold flex items-center mr-2">
                    <i class="bi bi-arrow-up-short text-lg"></i> 12%
                </span>
                <span>vs last month</span>
            </div>
        </div>

        <!-- Active Users -->
        <div class="card-kpi relative overflow-hidden group">
            <div class="flex justify-between items-start z-10 relative">
                <div>
                    <p class="text-xs font-bold uppercase tracking-wider text-grey mb-1">Active Users</p>
                    <h2 class="text-3xl font-bold text-dark">{{stats.totalUsers}}</h2>
                </div>
                <div class="p-2 bg-dark/5 rounded-lg text-dark">
                    <i class="bi bi-people-fill text-lg"></i>
                </div>
            </div>
            <div class="mt-4 flex items-center text-xs text-grey">
                <span class="text-green-600 font-bold flex items-center mr-2">
                    <i class="bi bi-arrow-up-short text-lg"></i> 5%
                </span>
                <span>vs last month</span>
            </div>
        </div>

        <!-- Pending / Avg Resolution -->
        <div class="card-kpi relative overflow-hidden group">
            <div class="flex justify-between items-start z-10 relative">
                <div>
                    <p class="text-xs font-bold uppercase tracking-wider text-grey mb-1">Avg. Resolution</p>
                    <h2 class="text-3xl font-bold text-dark">24h</h2>
                </div>
                <div class="p-2 bg-dark/5 rounded-lg text-dark">
                    <i class="bi bi-hourglass-split text-lg"></i>
                </div>
            </div>
            <div class="mt-4 flex items-center text-xs text-grey">
                <span class="text-red-500 font-bold flex items-center mr-2">
                    <i class="bi bi-arrow-down-short text-lg"></i> 2h
                </span>
                <span>slower than avg</span>
            </div>
        </div>

        <!-- Resolved Tickets -->
        <div class="card-kpi relative overflow-hidden group">
            <div class="flex justify-between items-start z-10 relative">
                <div>
                    <p class="text-xs font-bold uppercase tracking-wider text-grey mb-1">Resolved</p>
                    <h2 class="text-3xl font-bold text-dark">85%</h2>
                </div>
                <div class="p-2 bg-dark/5 rounded-lg text-dark">
                    <i class="bi bi-check-circle-fill text-lg"></i>
                </div>
            </div>
            <div class="mt-4 flex items-center text-xs text-grey">
                <div class="w-full bg-dark/10 rounded-full h-1.5 mt-1">
                    <div class="bg-dark h-1.5 rounded-full" style="width: 85%"></div>
                </div>
            </div>
        </div>
    </div>

    <!-- Section 3: Charts & Analytics Placeholders -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Main Chart -->
        <div class="card lg:col-span-2 p-6">
            <div class="flex justify-between items-center mb-6">
                <h3 class="text-lg font-bold text-dark dark:text-light">Tickets Created</h3>
                <select class="input-field py-1 px-2 text-xs w-auto">
                    <option>Last 7 Days</option>
                    <option>Last 30 Days</option>
                </select>
            </div>
            <!-- Placeholder Graph -->
            <div class="h-64 flex items-end justify-between gap-2 px-4">
                <div class="w-full bg-secondary/30 rounded-t-sm hover:bg-primary transition-colors h-[40%]"></div>
                <div class="w-full bg-secondary/30 rounded-t-sm hover:bg-primary transition-colors h-[60%]"></div>
                <div class="w-full bg-secondary/30 rounded-t-sm hover:bg-primary transition-colors h-[30%]"></div>
                <div class="w-full bg-secondary/30 rounded-t-sm hover:bg-primary transition-colors h-[80%]"></div>
                <div class="w-full bg-secondary/30 rounded-t-sm hover:bg-primary transition-colors h-[50%]"></div>
                <div class="w-full bg-secondary/30 rounded-t-sm hover:bg-primary transition-colors h-[70%]"></div>
                <div class="w-full bg-secondary/30 rounded-t-sm hover:bg-primary transition-colors h-[45%]"></div>
            </div>
            <div class="flex justify-between mt-2 text-xs text-grey px-4">
                <span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span><span>Sat</span><span>Sun</span>
            </div>
        </div>

        <!-- Donut Chart Placeholder -->
        <div class="card p-6">
            <h3 class="text-lg font-bold text-dark dark:text-light mb-6">By Priority</h3>
            <div class="flex items-center justify-center h-48 relative">
                <!-- Simple CSS Donut -->
                <div class="w-32 h-32 rounded-full border-8 border-secondary relative">
                    <div class="absolute inset-0 rounded-full border-8 border-primary border-t-transparent border-r-transparent rotate-45"></div>
                    <div class="absolute inset-0 rounded-full border-8 border-dark border-b-transparent border-l-transparent border-r-transparent -rotate-12"></div>
                </div>
                <div class="absolute text-center">
                    <span class="block text-2xl font-bold text-dark dark:text-light">142</span>
                    <span class="text-xs text-grey">Total</span>
                </div>
            </div>
            <div class="mt-4 space-y-2">
                <div class="flex items-center justify-between text-sm">
                    <div class="flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-dark"></span> <span class="text-grey">Urgent</span></div>
                    <span class="font-bold text-dark dark:text-light">15%</span>
                </div>
                <div class="flex items-center justify-between text-sm">
                    <div class="flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-primary"></span> <span class="text-grey">Medium</span></div>
                    <span class="font-bold text-dark dark:text-light">45%</span>
                </div>
                <div class="flex items-center justify-between text-sm">
                    <div class="flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-secondary"></span> <span class="text-grey">Low</span></div>
                    <span class="font-bold text-dark dark:text-light">40%</span>
                </div>
            </div>
        </div>
    </div>

    <!-- Section 4: Recent Tickets Table -->
    <div class="card">
        <div class="card-header flex justify-between items-center">
            <span>Recent Tickets</span>
            <a routerLink="/tickets" class="text-xs text-primary hover:underline">View All</a>
        </div>
        <div class="table-container border-0 rounded-none">
            <table class="data-table">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Title</th>
                        <th>Priority</th>
                        <th>Status</th>
                        <th>Assigned To</th>
                        <th>Date</th>
                        <th class="text-right">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr *ngFor="let ticket of recentTickets">
                        <td class="font-mono text-xs text-grey">#{{ticket.id}}</td>
                        <td class="font-medium">{{ticket.title}}</td>
                        <td>
                            <span class="badge" [ngClass]="{
                                'badge-urgent': ticket.priority === 'URGENT',
                                'badge-medium': ticket.priority === 'MEDIUM' || ticket.priority === 'HIGH',
                                'badge-low': ticket.priority === 'LOW'
                            }">{{ticket.priority}}</span>
                        </td>
                        <td>
                            <span class="badge" [ngClass]="{
                                'badge-new': ticket.status === 'NEW',
                                'badge-progress': ticket.status === 'IN_PROGRESS',
                                'badge-resolved': ticket.status === 'RESOLVED' || ticket.status === 'CLOSED'
                            }">{{ticket.status}}</span>
                        </td>
                        <td>
                            <div class="flex items-center gap-2">
                                <div class="w-6 h-6 rounded-full bg-secondary/30 flex items-center justify-center text-xs font-bold text-dark">
                                    {{ticket.assignedTo ? ticket.assignedTo.username.charAt(0).toUpperCase() : '?'}}
                                </div>
                                <span class="text-sm">{{ticket.assignedTo ? ticket.assignedTo.username : 'Unassigned'}}</span>
                            </div>
                        </td>
                        <td class="text-grey text-xs">{{ticket.createdAt | date:'MMM d, y'}}</td>
                        <td class="text-right">
                            <button class="btn btn-ghost p-1 rounded" [routerLink]="['/tickets', ticket.id]">
                                <i class="bi bi-three-dots"></i>
                            </button>
                        </td>
                    </tr>
                    <tr *ngIf="recentTickets.length === 0">
                        <td colspan="7" class="text-center py-8 text-grey">No recent tickets found.</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</div>
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\app\dashboard\dashboard.component.html"

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully updated {file_path}")
