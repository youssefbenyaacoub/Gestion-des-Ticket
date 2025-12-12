import { Component, OnInit } from '@angular/core';
import { WebService } from '../sevices/web.service';
import { ToastService } from '../sevices/toast.service';

@Component({
  selector: 'app-settings',
  templateUrl: './settings.component.html',
  styleUrls: ['./settings.component.css']
})
export class SettingsComponent implements OnInit {

  currentUser: any = {};
  passwordObj = {
    current: '',
    new: '',
    confirm: ''
  };
  isDarkTheme: boolean = false;

  constructor(private webService: WebService, private toastService: ToastService) { }

  ngOnInit() {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      this.currentUser = JSON.parse(userStr);
    }
    
    const savedTheme = localStorage.getItem('theme');
    this.isDarkTheme = savedTheme === 'dark';
  }

  updateProfile() {
    if (!this.currentUser.username || !this.currentUser.email) {
        this.toastService.show('Username and Email are required', 'error');
        return;
    }

    this.webService.put('users/' + this.currentUser.id, this.currentUser).subscribe(res => {
        localStorage.setItem('user', JSON.stringify(this.currentUser));
        this.toastService.show('Profile updated successfully', 'success');
    }, err => {
        this.toastService.show('Failed to update profile', 'error');
    });
  }

  changePassword() {
      if (this.passwordObj.new !== this.passwordObj.confirm) {
          this.toastService.show('New passwords do not match', 'error');
          return;
      }
      
      // In a real app, we would verify current password with backend
      // For this demo, we just update the password field on the user object
      if (this.passwordObj.current !== this.currentUser.password) {
           this.toastService.show('Current password is incorrect', 'error');
           return;
      }

      this.currentUser.password = this.passwordObj.new;
      this.updateProfile();
      
      // Reset fields
      this.passwordObj = { current: '', new: '', confirm: '' };
  }

  toggleTheme() {
      this.isDarkTheme = !this.isDarkTheme;
      if (this.isDarkTheme) {
          document.body.classList.add('dark-theme');
          localStorage.setItem('theme', 'dark');
      } else {
          document.body.classList.remove('dark-theme');
          localStorage.setItem('theme', 'light');
      }
  }
}
