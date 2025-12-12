import { Component, OnInit } from '@angular/core';
import { ToastService, ToastMessage } from '../sevices/toast.service';

@Component({
  selector: 'app-toast',
  template: `
    <div *ngIf="message" class="fixed top-4 right-4 z-[1100] animate-fade-in-up">
      <div class="flex items-center w-full max-w-xs p-4 text-gray-500 bg-white rounded-lg shadow dark:text-gray-400 dark:bg-gray-800 border-l-4" 
           [ngClass]="{
             'border-green-500': message.type === 'success',
             'border-red-500': message.type === 'error',
             'border-blue-500': message.type === 'info'
           }"
           role="alert">
        <div class="inline-flex items-center justify-center flex-shrink-0 w-8 h-8 rounded-lg"
             [ngClass]="{
                'text-green-500 bg-green-100 dark:bg-green-800 dark:text-green-200': message.type === 'success',
                'text-red-500 bg-red-100 dark:bg-red-800 dark:text-red-200': message.type === 'error',
                'text-blue-500 bg-blue-100 dark:bg-blue-800 dark:text-blue-200': message.type === 'info'
             }">
            <i class="bi" [ngClass]="{
                'bi-check-lg': message.type === 'success',
                'bi-exclamation-triangle-fill': message.type === 'error',
                'bi-info-circle-fill': message.type === 'info'
            }"></i>
        </div>
        <div class="ml-3 text-sm font-normal text-dark dark:text-light">{{ message.text }}</div>
        <button type="button" class="ml-auto -mx-1.5 -my-1.5 bg-white text-gray-400 hover:text-gray-900 rounded-lg focus:ring-2 focus:ring-gray-300 p-1.5 hover:bg-gray-100 inline-flex h-8 w-8 dark:text-gray-500 dark:hover:text-white dark:bg-gray-800 dark:hover:bg-gray-700" (click)="close()" aria-label="Close">
            <span class="sr-only">Close</span>
            <i class="bi bi-x text-lg"></i>
        </button>
      </div>
    </div>
  `,
  styles: []
})
export class ToastComponent implements OnInit {
  message: ToastMessage | null = null;

  constructor(private toastService: ToastService) {}

  ngOnInit() {
    this.toastService.toast$.subscribe(msg => this.message = msg);
  }

  close() {
    this.message = null;
  }
}
