import { Component, OnInit } from '@angular/core';
import { User } from '../interface/user.interface';
import { WebService } from '../sevices/web.service';
import { ToastService } from '../sevices/toast.service';
import { Modal } from 'bootstrap';

@Component({
  selector: 'app-user-management',
  templateUrl: './user-management.component.html',
  styleUrls: ['./user-management.component.css']
})
export class UserManagementComponent implements OnInit {

  users: User[] = [];
  userObj: User = {
    id: 0,
    username: '',
    email: '',
    role: 'SUPPORT',
    password: ''
  };
  isUpdate: boolean = false;

  constructor(private webService: WebService, private toastService: ToastService) { }

  ngOnInit() {
    this.getUsers();
  }

  getUsers() {
    this.webService.getUsers().subscribe(res => {
      this.users = res;
    });
  }

  resetForm() {
    this.userObj = {
      id: 0,
      username: '',
      email: '',
      role: 'SUPPORT',
      password: ''
    };
    this.isUpdate = false;
  }

  editUser(user: User) {
    this.userObj = { ...user };
    this.isUpdate = true;
  }

  saveUser() {
    if (!this.userObj.username || !this.userObj.email) {
        this.toastService.show('Please fill mandatory fields', 'error');
        return;
    }

    if (this.isUpdate) {
        this.webService.put('users/' + this.userObj.id, this.userObj).subscribe(res => {
            this.toastService.show('User updated successfully', 'success');
            this.getUsers();
            this.closeModal();
        });
    } else {
        this.webService.post('users', this.userObj).subscribe(res => {
            this.toastService.show('User created successfully', 'success');
            this.getUsers();
            this.closeModal();
        });
    }
  }

  closeModal() {
    const modalElement = document.getElementById('userModal');
    if (modalElement) {
      const modal = Modal.getInstance(modalElement);
      if (modal) {
        modal.hide();
      }
    }
  }

  deleteUser(user: User) {
      if(confirm('Are you sure?')) {
          this.webService.delete('users/' + user.id, user).subscribe(res => {
              this.toastService.show('User deleted', 'success');
              this.getUsers();
          });
      }
  }
}
