package org.websparrow.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import org.websparrow.entity.Ticket;
import org.websparrow.enums.Priority;
import org.websparrow.enums.Status;

@Repository
public interface TicketRepository extends JpaRepository<Ticket, Integer> {
    List<Ticket> findByStatus(Status status);
    List<Ticket> findByPriority(Priority priority);
    List<Ticket> findByTitleContainingIgnoreCase(String keyword);
    
    long countByStatus(Status status);
    long countByPriority(Priority priority);

    @org.springframework.data.jpa.repository.Query("SELECT t FROM Ticket t WHERE " +
           "(:status IS NULL OR t.status = :status) AND " +
           "(:priority IS NULL OR t.priority = :priority) AND " +
           "(:keyword IS NULL OR LOWER(t.title) LIKE LOWER(CONCAT('%', :keyword, '%')))")
    List<Ticket> searchTickets(@org.springframework.data.repository.query.Param("status") Status status, 
                               @org.springframework.data.repository.query.Param("priority") Priority priority, 
                               @org.springframework.data.repository.query.Param("keyword") String keyword);
}
