import { Component, OnInit } from '@angular/core';
import { Ticket } from '../interface/ticket.interface';
import { FormGroup, FormBuilder, FormControl, Validators } from '@angular/forms';
import { WebService } from '../sevices/web.service';

@Component({
  selector: 'app-ticket-view',
  templateUrl: './ticket-view.component.html',
  styleUrls: ['./ticket-view.component.css']
})
export class TicketViewComponent implements OnInit {

  ngOnInit(): void {
    this.createForm();
    this.getData();
  }
  url: string = 'tickets';
  title = 'Ticket Management System';
  ticketList: Array<Ticket> = [];
  ticket: Ticket | undefined = undefined;
  myForm: FormGroup = new FormGroup({});

  constructor(private webService: WebService, private formBuilder: FormBuilder) { }

  private createForm() {
    this.myForm = this.formBuilder.group({
      id: new FormControl(this.ticket ? this.ticket.id : null),
      title: new FormControl(this.ticket ? this.ticket.title : '', Validators.required),
      description: new FormControl(this.ticket ? this.ticket.description : '', Validators.required),
      priority: new FormControl(this.ticket ? this.ticket.priority : 'MEDIUM', Validators.required),
      status: new FormControl(this.ticket ? this.ticket.status : 'NEW', Validators.required),
      assignedTo: new FormControl(this.ticket ? this.ticket.assignedTo : '')
    });
  }

  submitForm(data: FormGroup) {
    if (data.valid)
      this.addTicket(data.value)
  }

  getData(): void {
    this.webService.get(this.url).subscribe((res: any) => {
      let response = JSON.parse(JSON.stringify(res))
      this.ticketList = response.data
    })
  }

  addTicket(ticket: Ticket): void {
    if (this.ticket) {
      this.webService.put(this.url, ticket).subscribe((res: any) => {
        this.getData()
        this.resetForm()
      }, (error: any) => {
      })
    } else {
      this.webService.post(this.url, ticket).subscribe((res: any) => {
        this.getData()
        this.resetForm()
      }, (error: any) => {
      })
    }
  }

  edit(ticket: Ticket): void {
    this.ticket = ticket
    this.myForm.controls['id'].setValue(this.ticket.id)
    this.myForm.controls['title'].setValue(this.ticket.title)
    this.myForm.controls['description'].setValue(this.ticket.description)
    this.myForm.controls['priority'].setValue(this.ticket.priority)
    this.myForm.controls['status'].setValue(this.ticket.status)
    this.myForm.controls['assignedTo'].setValue(this.ticket.assignedTo)
  }

  delete(ticket: Ticket): void {
    this.webService.delete(this.url, ticket).subscribe((res: any) => {
      this.getData()
    }, (error: any) => {
    })
  }

  resetForm(): void {
    this.myForm.reset();
    this.myForm.controls['priority'].setValue('MEDIUM');
    this.myForm.controls['status'].setValue('NEW');
    this.ticket = undefined;
  }
}
