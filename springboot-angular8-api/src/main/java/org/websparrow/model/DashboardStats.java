package org.websparrow.model;

import java.util.Map;

public class DashboardStats {
    private long totalTickets;
    private long totalUsers;
    private Map<String, Long> ticketsByStatus;
    private Map<String, Long> ticketsByPriority;

    public DashboardStats(long totalTickets, long totalUsers, Map<String, Long> ticketsByStatus, Map<String, Long> ticketsByPriority) {
        this.totalTickets = totalTickets;
        this.totalUsers = totalUsers;
        this.ticketsByStatus = ticketsByStatus;
        this.ticketsByPriority = ticketsByPriority;
    }

    public long getTotalTickets() {
        return totalTickets;
    }

    public void setTotalTickets(long totalTickets) {
        this.totalTickets = totalTickets;
    }

    public long getTotalUsers() {
        return totalUsers;
    }

    public void setTotalUsers(long totalUsers) {
        this.totalUsers = totalUsers;
    }

    public Map<String, Long> getTicketsByStatus() {
        return ticketsByStatus;
    }

    public void setTicketsByStatus(Map<String, Long> ticketsByStatus) {
        this.ticketsByStatus = ticketsByStatus;
    }

    public Map<String, Long> getTicketsByPriority() {
        return ticketsByPriority;
    }

    public void setTicketsByPriority(Map<String, Long> ticketsByPriority) {
        this.ticketsByPriority = ticketsByPriority;
    }
}
