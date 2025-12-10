package org.websparrow.controller;

import java.util.Date;
import java.util.HashMap;
import java.util.Map;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.websparrow.enums.Priority;
import org.websparrow.enums.Status;
import org.websparrow.model.DashboardStats;
import org.websparrow.model.Response;
import org.websparrow.repository.TicketRepository;
import org.websparrow.repository.UserRepository;

@RestController
@RequestMapping("/dashboard")
public class DashboardController {

    @Autowired
    private TicketRepository ticketRepository;

    @Autowired
    private UserRepository userRepository;

    @GetMapping("/stats")
    public ResponseEntity<Response> getStats() {
        long totalTickets = ticketRepository.count();
        long totalUsers = userRepository.count();

        Map<String, Long> ticketsByStatus = new HashMap<>();
        for (Status status : Status.values()) {
            ticketsByStatus.put(status.name(), ticketRepository.countByStatus(status));
        }

        Map<String, Long> ticketsByPriority = new HashMap<>();
        for (Priority priority : Priority.values()) {
            ticketsByPriority.put(priority.name(), ticketRepository.countByPriority(priority));
        }

        DashboardStats stats = new DashboardStats(totalTickets, totalUsers, ticketsByStatus, ticketsByPriority);
        return ResponseEntity.status(HttpStatus.OK).body(new Response(stats, new Date()));
    }
}
