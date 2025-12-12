import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { FormsModule, ReactiveFormsModule } from "@angular/forms";
import { HttpClientModule } from "@angular/common/http";
import { AppRoutingModule } from './app-routing.module';
import { LucideAngularModule, Gauge, ListChecks, AlertCircle, Users, Terminal, Trello, LayoutGrid, Sun, Moon, Bell, ChevronDown, User, Settings, LogOut, Search, TicketPlus, Timer, CheckCheck, ArrowUpRight, ArrowDownRight, Filter, Download, Plus, PenLine, Trash2 } from 'lucide-angular';
import { AppComponent } from './app.component';
import { TicketViewComponent } from './ticket-view/ticket-view.component';
import { DashboardComponent } from './dashboard/dashboard.component';
import { WebService } from "./sevices/web.service";
import { ToastComponent } from './toast/toast.component';
import { LoginComponent } from './login/login.component';
import { UserManagementComponent } from './user-management/user-management.component';
import { SystemLogsComponent } from './system-logs/system-logs.component';
import { BoardComponent } from './board/board.component';
import { SettingsComponent } from './settings/settings.component';
import { TicketDetailsComponent } from './ticket-details/ticket-details.component';
import { NgChartsModule } from 'ng2-charts';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

@NgModule({
  declarations: [
    AppComponent,
    TicketViewComponent,
    DashboardComponent,
    ToastComponent,
    LoginComponent,
    UserManagementComponent,
    SystemLogsComponent,
    BoardComponent,
    SettingsComponent,
    TicketDetailsComponent
  ],
  imports: [
    BrowserModule,
    FormsModule,
    ReactiveFormsModule,
    HttpClientModule,
    AppRoutingModule,
    LucideAngularModule.pick({ Gauge, ListChecks, AlertCircle, Users, Terminal, Trello, LayoutGrid, Sun, Moon, Bell, ChevronDown, User, Settings, LogOut, Search, TicketPlus, Timer, CheckCheck, ArrowUpRight, ArrowDownRight, Filter, Download, Plus, PenLine, Trash2 }),
    NgChartsModule
  ],
  providers: [WebService],
  bootstrap: [AppComponent]
})
export class AppModule { }