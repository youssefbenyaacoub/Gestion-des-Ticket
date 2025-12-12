import { Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { Ticket } from '../interface/ticket.interface';
import { User } from '../interface/user.interface';
import { ToastService } from '../sevices/toast.service';
import { WebService } from '../sevices/web.service';
import { Modal } from 'bootstrap';

@Component({
  selector: 'app-ticket-view',
  templateUrl: './ticket-view.component.html',
  styleUrls: ['./ticket-view.component.css']
})
export class TicketViewComponent implements OnInit {

  url: string = 'tickets';
  ticketList: Ticket[] = [];
  userList: User[] = [];

  ticket: Ticket = {
    id: 0,
    title: '',
    description: '',
    priority: 'MEDIUM',
    status: 'NEW',
    createdBy: '',
    assignedTo: '',
    createdDate: new Date(),
    lastUpdatedDate: new Date()
  };
  editMode: boolean = false;

  // Search filters
  searchKeyword: string = '';
  searchStatus: string = '';
  searchPriority: string = '';
  
  currentUser: any = null;

  constructor(private webService: WebService, private toastService: ToastService, private route: ActivatedRoute) { }

  ngOnInit(): void {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      this.currentUser = JSON.parse(userStr);
    }
    
    this.route.queryParams.subscribe(params => {
        if (params['unassigned'] === 'true') {
            this.getUnassignedTickets();
        } else {
            this.getData();
        }
    });

    this.getUsers();
  }

  isAdmin(): boolean {
    return this.currentUser && this.currentUser.role === 'ADMIN';
  }

  getUnassignedTickets() {
      this.webService.get(this.url).subscribe((res: any) => {
        this.ticketList = res.data.filter((t: Ticket) => !t.assignedTo);
      });
  }

  getData(): void {
    this.webService.get(this.url).subscribe((res: any) => {
      if (this.currentUser && this.currentUser.role !== 'ADMIN') {
        // Filter for non-admin users: Created by me OR Assigned to me
        this.ticketList = res.data.filter((t: Ticket) => 
            t.createdBy === this.currentUser.username || 
            t.assignedTo === this.currentUser.username
        );
      } else {
        this.ticketList = res.data;
      }
    });
  }

  getUsers(): void {
    this.webService.getUsers().subscribe((res: any) => {
      // UserController returns a direct list, not wrapped in a Response object
      this.userList = res;
    });
  }

  searchTickets(): void {
    // Construct query params
    let params: any = {};
    if (this.searchKeyword) params.keyword = this.searchKeyword;
    if (this.searchStatus) params.status = this.searchStatus;
    if (this.searchPriority) params.priority = this.searchPriority;

    // If no filters, get all
    if (Object.keys(params).length === 0) {
      this.getData();
      return;
    }

    this.webService.searchTickets(this.searchKeyword, this.searchStatus, this.searchPriority).subscribe((res: any) => {
      this.ticketList = res.data;
    });
  }

  resetForm(): void {
    this.editMode = false;
    this.ticket = {
      id: 0,
      title: '',
      description: '',
      priority: 'MEDIUM',
      status: 'NEW',
      createdBy: this.currentUser.username,
      assignedTo: '',
      createdDate: new Date(),
      lastUpdatedDate: new Date()
    };
  }

  editTicket(ticket: Ticket): void {
    this.editMode = true;
    // Create a copy to avoid modifying the list directly
    this.ticket = { ...ticket };
  }

  handleTicket(): void {
    if (this.editMode) {
      this.updateTicket();
    } else {
      this.createTicket();
    }
  }

  createTicket(): void {
    this.webService.post(this.url, this.ticket).subscribe(
      (res: any) => {
        this.toastService.show('Ticket created successfully!', 'success');
        this.getData(); // Refresh list
        this.closeModal();
      },
      (err) => {
        this.toastService.show('Failed to create ticket.', 'error');
      }
    );
  }

  updateTicket(): void {
    this.webService.put(this.url, this.ticket).subscribe(
      (res: any) => {
        this.toastService.show('Ticket updated successfully!', 'success');
        this.getData(); // Refresh list
        this.closeModal();
      },
      (err) => {
        this.toastService.show('Failed to update ticket.', 'error');
      }
    );
  }

  closeModal(): void {
    const modalElement = document.getElementById('ticketModal');
    if (modalElement) {
      const modal = Modal.getInstance(modalElement);
      if (modal) {
        modal.hide();
      } else {
        // Fallback if instance not found (e.g. if opened via data attributes but instance not tracked)
        const bootstrapModal = new Modal(modalElement);
        bootstrapModal.hide();
      }
      
      // Force cleanup of backdrop if it persists
      const backdrops = document.getElementsByClassName('modal-backdrop');
      while(backdrops.length > 0){
        backdrops[0].parentNode?.removeChild(backdrops[0]);
      }
      document.body.classList.remove('modal-open');
      document.body.style.overflow = '';
      document.body.style.paddingRight = '';
    }
  }

  deleteTicket(ticket: Ticket): void {
    if (confirm(`Are you sure you want to delete ticket #${ticket.id}?`)) {
      this.webService.delete(`${this.url}/${ticket.id}`, ticket).subscribe(
        (res) => {
          this.toastService.show('Ticket deleted successfully!', 'success');
          this.getData(); // Refresh list
        },
        (err) => {
          this.toastService.show('Failed to delete ticket.', 'error');
        }
      );
    }
  }
}

