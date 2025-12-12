
import os

html_content = """<div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
            <h1 class="text-2xl font-bold text-dark dark:text-light">{{ currentUser?.role === 'ADMIN' ? 'All Issues' : 'My Issues' }}</h1>
            <p class="text-sm text-grey">
                {{ currentUser?.role === 'ADMIN' ? 'Manage all issues in the project' : 'Issues assigned to you or reported by you' }}
            </p>
        </div>
        <button class="btn btn-primary" (click)="resetForm()" data-bs-toggle="modal" data-bs-target="#ticketModal">
            <i class="bi bi-plus-lg me-2"></i> Create Issue
        </button>
    </div>

    <!-- Search and Filter Section -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-4">
        <div class="md:col-span-6">
            <div class="relative">
                <span class="absolute inset-y-0 left-0 flex items-center pl-3 text-grey">
                    <i class="bi bi-search"></i>
                </span>
                <input type="text" class="input-field pl-10" placeholder="Search issues by title or ID..." [(ngModel)]="searchKeyword" (keyup.enter)="searchTickets()">
            </div>
        </div>
        <div class="md:col-span-3">
            <select class="input-field" [(ngModel)]="searchStatus" (change)="searchTickets()">
                <option value="">Status: All</option>
                <option value="NEW">New</option>
                <option value="IN_PROGRESS">In Progress</option>
                <option value="RESOLVED">Resolved</option>
                <option value="CLOSED">Closed</option>
            </select>
        </div>
        <div class="md:col-span-3">
            <select class="input-field" [(ngModel)]="searchPriority" (change)="searchTickets()">
                <option value="">Priority: All</option>
                <option value="URGENT">Urgent</option>
                <option value="HIGH">High</option>
                <option value="MEDIUM">Medium</option>
                <option value="LOW">Low</option>
            </select>
        </div>
    </div>

    <!-- Ticket List (Issue Navigator) -->
    <div class="card">
        <div class="table-container border-0 rounded-none">
            <table class="data-table">
                <thead>
                    <tr>
                        <th style="width: 80px;">Key</th>
                        <th>Summary</th>
                        <th>Priority</th>
                        <th>Status</th>
                        <th>Reporter</th>
                        <th>Assignee</th>
                        <th class="text-right">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr *ngFor="let ticket of ticketList; let i=index">
                        <td class="font-mono text-xs text-grey">TIC-{{ticket.id}}</td>
                        <td>
                            <div class="font-medium text-dark dark:text-light">{{ticket.title}}</div>
                            <div class="text-xs text-grey truncate max-w-xs">{{ticket.description}}</div>
                        </td>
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
                            }">{{ticket.status.replace('_', ' ')}}</span>
                        </td>
                        <td>
                            <div class="flex items-center gap-2">
                                <div class="w-6 h-6 rounded-full bg-light border flex items-center justify-center text-xs font-bold text-grey">
                                    {{ticket.createdBy ? ticket.createdBy.charAt(0).toUpperCase() : 'S'}}
                                </div>
                                <span class="text-sm">{{ticket.createdBy ? ticket.createdBy : 'System'}}</span>
                            </div>
                        </td>
                        <td>
                            <div class="flex items-center gap-2">
                                <div class="w-6 h-6 rounded-full bg-secondary/30 flex items-center justify-center text-xs font-bold text-dark">
                                    {{ticket.assignedTo ? ticket.assignedTo.charAt(0).toUpperCase() : 'U'}}
                                </div>
                                <span class="text-sm">{{ticket.assignedTo ? ticket.assignedTo : 'Unassigned'}}</span>
                            </div>
                        </td>
                        <td class="text-right">
                            <div class="flex justify-end gap-2">
                                <button class="btn btn-ghost p-1.5 rounded" (click)="editTicket(ticket)" data-bs-toggle="modal" data-bs-target="#ticketModal">
                                    <i class="bi bi-pencil"></i>
                                </button>
                                <button class="btn btn-ghost p-1.5 rounded text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20" (click)="deleteTicket(ticket)">
                                    <i class="bi bi-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                    <tr *ngIf="ticketList.length === 0">
                        <td colspan="7" class="text-center py-12">
                            <div class="flex flex-col items-center justify-center text-grey">
                                <i class="bi bi-inbox text-4xl mb-2 opacity-50"></i>
                                <p>No issues found matching your criteria.</p>
                            </div>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
        
        <!-- Pagination -->
        <div class="p-4 border-t border-secondary/20 flex justify-between items-center">
            <div class="text-xs text-grey">
                Showing <span class="font-bold text-dark dark:text-light">{{ticketList.length}}</span> issues
            </div>
            <div class="flex gap-2">
                <button class="btn btn-secondary py-1 px-3 text-xs" [disabled]="true">Previous</button>
                <button class="btn btn-secondary py-1 px-3 text-xs" [disabled]="true">Next</button>
            </div>
        </div>
    </div>
</div>

<!-- Modal -->
<div class="modal fade" id="ticketModal" tabindex="-1" aria-labelledby="ticketModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-lg">
        <div class="modal-content bg-white dark:bg-dark border border-secondary/20 shadow-xl rounded-lg">
            <div class="modal-header border-b border-secondary/20 p-4">
                <h5 class="modal-title text-lg font-bold text-dark dark:text-light" id="ticketModalLabel">{{isUpdate ? 'Edit Issue' : 'Create Issue'}}</h5>
                <button type="button" class="btn-close dark:invert" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <div class="modal-body p-6">
                <form>
                    <div class="mb-4">
                        <label for="title" class="block text-xs font-bold text-grey uppercase mb-1">Summary</label>
                        <input type="text" class="input-field" id="title" name="title" [(ngModel)]="ticketObj.title" required>
                    </div>
                    <div class="mb-4">
                        <label for="description" class="block text-xs font-bold text-grey uppercase mb-1">Description</label>
                        <textarea class="input-field" id="description" name="description" rows="4" [(ngModel)]="ticketObj.description"></textarea>
                    </div>
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
                        <div>
                            <label for="priority" class="block text-xs font-bold text-grey uppercase mb-1">Priority</label>
                            <select class="input-field" id="priority" name="priority" [(ngModel)]="ticketObj.priority">
                                <option value="LOW">Low</option>
                                <option value="MEDIUM">Medium</option>
                                <option value="HIGH">High</option>
                                <option value="URGENT">Urgent</option>
                            </select>
                        </div>
                        <div>
                            <label for="status" class="block text-xs font-bold text-grey uppercase mb-1">Status</label>
                            <select class="input-field" id="status" name="status" [(ngModel)]="ticketObj.status">
                                <option value="NEW">New</option>
                                <option value="IN_PROGRESS">In Progress</option>
                                <option value="RESOLVED">Resolved</option>
                                <option value="CLOSED">Closed</option>
                            </select>
                        </div>
                    </div>
                    <div class="mb-4">
                        <label for="assignedTo" class="block text-xs font-bold text-grey uppercase mb-1">Assignee</label>
                        <select class="input-field" id="assignedTo" name="assignedTo" [(ngModel)]="ticketObj.assignedTo">
                            <option [ngValue]="null">Unassigned</option>
                            <option *ngFor="let user of userList" [value]="user.username">{{user.username}}</option>
                        </select>
                    </div>
                </form>
            </div>
            <div class="modal-footer border-t border-secondary/20 p-4 bg-light/50 dark:bg-dark/50">
                <button type="button" class="btn btn-ghost text-grey hover:text-dark dark:hover:text-light" data-bs-dismiss="modal">Cancel</button>
                <button type="button" class="btn btn-primary" (click)="updateTicket()" *ngIf="isUpdate" data-bs-dismiss="modal">Update Issue</button>
                <button type="button" class="btn btn-primary" (click)="addTicket()" *ngIf="!isUpdate" data-bs-dismiss="modal">Create Issue</button>
            </div>
        </div>
    </div>
</div>
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\app\ticket-view\ticket-view.component.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully updated {file_path}")
