import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { WebService } from '../sevices/web.service';
import { ToastService } from '../sevices/toast.service';

@Component({
  selector: 'app-login',
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.css']
})
export class LoginComponent {
  isLoginMode = true;
  companyCode = '';
  user = {
    username: '',
    email: '',
    password: '',
    role: 'USER'
  };
  showPassword = false;

  constructor(private webService: WebService, private router: Router, private toastService: ToastService) {}

  toggleMode() {
    this.isLoginMode = !this.isLoginMode;
  }

  togglePasswordVisibility() {
    this.showPassword = !this.showPassword;
  }

  onSubmit() {
    if (this.isLoginMode) {
      // Login logic
      this.webService.login({ email: this.user.email, password: this.user.password }).subscribe(
        (res: any) => {
          console.log('Server response:', res); // Log the full response
          // The login endpoint returns the user object directly, not wrapped in a 'data' property.
          if (res) { 
            this.toastService.show('Login successful!', 'success');
            localStorage.setItem('user', JSON.stringify(res)); // Store the whole user object
            this.router.navigate(['/dashboard']);
          } else {
            this.toastService.show('Login failed: Invalid credentials.', 'error');
          }
        },
        (error) => {
          console.error('Server error response:', error); // Log the full error
          this.toastService.show('Login failed: Server error.', 'error');
        }
      );
    } else {
      // Registration logic
      const registrationData = { ...this.user, companyCode: this.companyCode };
      this.webService.register(registrationData).subscribe(
        (res: any) => {
          this.toastService.show('Registration successful! Please log in.', 'success');
          this.isLoginMode = true; // Switch to login mode after registration
        },
        (error) => {
          console.error(error);
          this.toastService.show('Registration failed: ' + (error.error.message || 'Server error.'), 'error');
        }
      );
    }
  }
}
