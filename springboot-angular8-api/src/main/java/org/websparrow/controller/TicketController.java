package org.websparrow.controller;

import java.util.Date;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import org.websparrow.entity.Ticket;
import org.websparrow.enums.Priority;
import org.websparrow.enums.Status;
import org.websparrow.model.Response;
import org.websparrow.service.TicketService;

@RestController
@RequestMapping("/tickets")
public class TicketController {

	@Autowired
	private TicketService ticketService;

	@GetMapping
	public ResponseEntity<Response> get() {
		return ResponseEntity.status(HttpStatus.OK)
				.body(new Response(ticketService.get(), new Date()));
	}

	@PostMapping
	public ResponseEntity<Response> save(@RequestBody Ticket ticket) {
		return ResponseEntity.status(HttpStatus.OK)
				.body(new Response(ticketService.save(ticket), new Date()));
	}

	@PutMapping
	public ResponseEntity<Response> update(@RequestBody Ticket ticket) {
		return ResponseEntity.status(HttpStatus.OK)
				.body(new Response(ticketService.save(ticket), new Date()));
	}

	@DeleteMapping
	public ResponseEntity<Response> delete(@RequestParam("id") int id) {
		ticketService.delete(id);
		return ResponseEntity.status(HttpStatus.OK)
				.body(new Response(true, new Date()));
	}

    @GetMapping("/search")
    public ResponseEntity<Response> search(@RequestParam("keyword") String keyword) {
        return ResponseEntity.status(HttpStatus.OK)
                .body(new Response(ticketService.search(keyword), new Date()));
    }

    @GetMapping("/status")
    public ResponseEntity<Response> findByStatus(@RequestParam("status") Status status) {
        return ResponseEntity.status(HttpStatus.OK)
                .body(new Response(ticketService.findByStatus(status), new Date()));
    }

    @GetMapping("/priority")
    public ResponseEntity<Response> findByPriority(@RequestParam("priority") Priority priority) {
        return ResponseEntity.status(HttpStatus.OK)
                .body(new Response(ticketService.findByPriority(priority), new Date()));
    }
}
