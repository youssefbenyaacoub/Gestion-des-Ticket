import { Component, OnInit } from '@angular/core';

@Component({
  selector: 'app-system-logs',
  templateUrl: './system-logs.component.html',
  styleUrls: ['./system-logs.component.css']
})
export class SystemLogsComponent implements OnInit {

  logs: any[] = [
      { timestamp: new Date(), level: 'INFO', message: 'System started' },
      { timestamp: new Date(), level: 'INFO', message: 'Database connection established' },
      { timestamp: new Date(), level: 'WARN', message: 'High memory usage detected' },
      { timestamp: new Date(), level: 'INFO', message: 'User admin logged in' },
      { timestamp: new Date(), level: 'ERROR', message: 'Failed to send email notification' }
  ];

  constructor() { }

  ngOnInit() {
  }

}
