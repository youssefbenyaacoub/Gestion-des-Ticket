import { environment } from "../../environments/environment";
import { Observable } from 'rxjs';
import { Ticket } from '../interface/ticket.interface';
import { HttpClient } from "@angular/common/http";
import { Injectable } from "@angular/core";

@Injectable()
export class WebService {

    constructor(private httpClient: HttpClient) { }

    serverUrl: string = "http://localhost:8081/api/"

    get(url: string): Observable<any> {
        return this.httpClient.get(this.serverUrl + url);
    }

    post(url: string, data: any): Observable<any> {
        return this.httpClient.post(this.serverUrl + url, data);
    }

    put(url: string, data: any): Observable<any> {
        return this.httpClient.put(this.serverUrl + url, data);
    }

    delete(url: string, data: any): Observable<any> {
        return this.httpClient.delete(this.serverUrl + url, { params: { id: data.id + "" } });
    }

    getUsers(): Observable<any> {
        return this.httpClient.get(this.serverUrl + 'users');
    }

    login(user: any): Observable<any> {
        return this.httpClient.post(this.serverUrl + 'users/login', user);
    }

    register(user: any): Observable<any> {
        return this.httpClient.post(this.serverUrl + 'users', user);
    }

    searchTickets(status: string, priority: string, keyword: string): Observable<any> {
        let params: any = {};
        if (status) params.status = status;
        if (priority) params.priority = priority;
        if (keyword) params.keyword = keyword;
        return this.httpClient.get(this.serverUrl + 'tickets/search', { params: params });
    }

    getDashboardStats(): Observable<any> {
        return this.httpClient.get(this.serverUrl + 'dashboard/stats');
    }
}