import { Component, OnInit } from '@angular/core';
import { Ticket } from '../interface/ticket.interface';
import { WebService } from '../sevices/web.service';
import { ToastService } from '../sevices/toast.service';

@Component({
  selector: 'app-board',
  templateUrl: './board.component.html',
  styleUrls: ['./board.component.css']
})
export class BoardComponent implements OnInit {

  tickets: Ticket[] = [];
  columns: { name: string, status: string, items: Ticket[] }[] = [
      { name: 'New', status: 'NEW', items: [] },
      { name: 'In Progress', status: 'IN_PROGRESS', items: [] },
      { name: 'Resolved', status: 'RESOLVED', items: [] },
      { name: 'Closed', status: 'CLOSED', items: [] }
  ];

  constructor(private webService: WebService, private toastService: ToastService) { }

  ngOnInit() {
    this.loadTickets();
  }

  loadTickets() {
    this.webService.get('tickets').subscribe((res: any) => {
        this.tickets = res.data;
        this.distributeTickets();
    });
  }

  distributeTickets() {
      // Reset columns
      this.columns.forEach(col => col.items = []);
      
      this.tickets.forEach(ticket => {
          const col = this.columns.find(c => c.status === ticket.status);
          if (col) {
              col.items.push(ticket);
          }
      });
  }

  updateStatus(ticket: Ticket, newStatus: string) {
      ticket.status = newStatus as any;
      this.webService.put('tickets', ticket).subscribe(res => {
          this.toastService.show('Ticket status updated', 'success');
          this.loadTickets();
      });
  }
}
