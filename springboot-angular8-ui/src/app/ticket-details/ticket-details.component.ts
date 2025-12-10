
import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { WebService } from '../sevices/web.service';
import { Ticket } from '../interface/ticket.interface';
import { ToastService } from '../sevices/toast.service';

@Component({
  selector: 'app-ticket-details',
  templateUrl: './ticket-details.component.html',
  styleUrls: ['./ticket-details.component.css']
})
export class TicketDetailsComponent implements OnInit {
  ticket: Ticket | null = null;
  isLoading: boolean = true;
  currentUser: any = null;
  isEditing: boolean = false;
  editTicketObj: Partial<Ticket> = {};

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private webService: WebService,
    private toastService: ToastService
  ) { }

  ngOnInit() {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      this.currentUser = JSON.parse(userStr);
    }

    this.route.params.subscribe(params => {
      if (params['id']) {
        this.loadTicket(params['id']);
      }
    });
  }

  loadTicket(id: number) {
    this.isLoading = true;
    this.webService.get(`tickets/${id}`).subscribe(
      (res: any) => {
        this.ticket = res.data || res;
        this.isLoading = false;
      },
      (error) => {
        console.error('Error loading ticket', error);
        this.toastService.show('Error loading ticket details', 'error');
        this.isLoading = false;
        this.router.navigate(['/tickets']);
      }
    );
  }

  toggleEdit() {
    this.isEditing = !this.isEditing;
    if (this.isEditing && this.ticket) {
      this.editTicketObj = { ...this.ticket };
    }
  }

  saveTicket() {
    if (!this.editTicketObj) return;

    this.webService.put('tickets', this.editTicketObj).subscribe(
      (res: any) => {
        this.ticket = res.data || res;
        this.isEditing = false;
        this.toastService.show('Ticket updated successfully', 'success');
      },
      (error) => {
        this.toastService.show('Failed to update ticket', 'error');
      }
    );
  }

  updateStatus(status: string) {
    if (!this.ticket) return;
    
    const updatedTicket = { ...this.ticket, status: status };
    this.webService.put('tickets', updatedTicket).subscribe(
      (res: any) => {
        this.ticket = res.data || res;
        this.toastService.show(`Ticket status updated to ${status}`, 'success');
      },
      (error) => {
        this.toastService.show('Failed to update status', 'error');
      }
    );
  }

  deleteTicket() {
    if (!this.ticket || !confirm('Are you sure you want to delete this ticket?')) return;

    this.webService.delete('tickets', { id: this.ticket.id }).subscribe(
      () => {
        this.toastService.show('Ticket deleted successfully', 'success');
        this.router.navigate(['/tickets']);
      },
      (error) => {
        this.toastService.show('Failed to delete ticket', 'error');
      }
    );
  }

  goBack() {
    this.router.navigate(['/tickets']);
  }
}
