
import os

html_content = """<div class="h-[calc(100vh-64px)] overflow-x-auto p-6">
    <!-- Header -->
    <div class="flex justify-between items-center mb-6">
        <div>
            <h1 class="text-2xl font-bold text-dark dark:text-light">Kanban Board</h1>
            <p class="text-sm text-grey">Visualize and manage work in progress</p>
        </div>
    </div>

    <!-- Board Columns -->
    <div class="flex gap-6 h-[calc(100%-80px)] min-w-[1200px]">
        <div class="flex-1 min-w-[300px] flex flex-col bg-secondary/10 rounded-xl p-4" *ngFor="let col of columns">
            <!-- Column Header -->
            <div class="flex justify-between items-center mb-4">
                <h3 class="font-bold text-dark dark:text-light uppercase text-sm tracking-wider">{{col.name}}</h3>
                <span class="bg-white dark:bg-dark text-dark dark:text-light text-xs font-bold px-2 py-1 rounded-full shadow-sm border border-secondary/20">{{col.items.length}}</span>
            </div>
            
            <!-- Column Content -->
            <div class="flex-1 overflow-y-auto space-y-3 pr-2 custom-scrollbar">
                <div class="card p-4 cursor-pointer hover:shadow-md transition-all duration-200 border-l-4" 
                     *ngFor="let ticket of col.items"
                     [ngClass]="{
                        'border-l-blue-500': ticket.priority === 'LOW',
                        'border-l-yellow-500': ticket.priority === 'MEDIUM',
                        'border-l-orange-500': ticket.priority === 'HIGH',
                        'border-l-red-500': ticket.priority === 'URGENT'
                     }">
                    
                    <div class="flex justify-between items-start mb-2">
                        <span class="font-mono text-xs text-grey">TIC-{{ticket.id}}</span>
                        <div class="flex gap-1">
                            <button class="w-6 h-6 rounded hover:bg-secondary/20 flex items-center justify-center text-grey transition-colors" *ngIf="col.status !== 'NEW'" (click)="updateStatus(ticket, 'NEW')" title="Move to New">
                                <i class="bi bi-arrow-left text-xs"></i>
                            </button>
                            <button class="w-6 h-6 rounded hover:bg-secondary/20 flex items-center justify-center text-grey transition-colors" *ngIf="col.status !== 'CLOSED'" (click)="updateStatus(ticket, 'CLOSED')" title="Move to Closed">
                                <i class="bi bi-arrow-right text-xs"></i>
                            </button>
                        </div>
                    </div>
                    
                    <h4 class="font-bold text-dark dark:text-light text-sm mb-2 line-clamp-2">{{ticket.title}}</h4>
                    <p class="text-xs text-grey mb-4 line-clamp-3">{{ticket.description}}</p>
                    
                    <div class="flex justify-between items-center pt-3 border-t border-secondary/10">
                        <div class="flex items-center gap-2">
                            <div class="w-6 h-6 rounded-full bg-secondary/30 flex items-center justify-center text-xs font-bold text-dark">
                                {{ticket.assignedTo ? ticket.assignedTo.charAt(0).toUpperCase() : 'U'}}
                            </div>
                            <span class="text-xs text-grey">{{ticket.assignedTo ? ticket.assignedTo : 'Unassigned'}}</span>
                        </div>
                        <span class="badge text-[10px] py-0.5 px-1.5" [ngClass]="{
                            'badge-urgent': ticket.priority === 'URGENT',
                            'badge-medium': ticket.priority === 'MEDIUM' || ticket.priority === 'HIGH',
                            'badge-low': ticket.priority === 'LOW'
                        }">{{ticket.priority}}</span>
                    </div>
                    
                    <!-- Status Actions (More detailed) -->
                    <div class="grid grid-cols-4 gap-1 mt-3 pt-2 border-t border-secondary/10">
                        <button class="text-[10px] py-1 rounded hover:bg-secondary/20 text-grey" [class.text-primary]="col.status === 'NEW'" (click)="updateStatus(ticket, 'NEW')">New</button>
                        <button class="text-[10px] py-1 rounded hover:bg-secondary/20 text-grey" [class.text-primary]="col.status === 'IN_PROGRESS'" (click)="updateStatus(ticket, 'IN_PROGRESS')">Prog</button>
                        <button class="text-[10px] py-1 rounded hover:bg-secondary/20 text-grey" [class.text-primary]="col.status === 'RESOLVED'" (click)="updateStatus(ticket, 'RESOLVED')">Res</button>
                        <button class="text-[10px] py-1 rounded hover:bg-secondary/20 text-grey" [class.text-primary]="col.status === 'CLOSED'" (click)="updateStatus(ticket, 'CLOSED')">Cls</button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\app\board\board.component.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully updated {file_path}")
