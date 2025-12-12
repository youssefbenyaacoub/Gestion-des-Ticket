package org.websparrow;

import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import org.websparrow.entity.User;
import org.websparrow.repository.UserRepository;
import java.util.List;

@SpringBootApplication
public class SpringAngularApplication {

	public static void main(String[] args) {
		SpringApplication.run(SpringAngularApplication.class, args);
	}

    @Bean
    CommandLineRunner init(UserRepository userRepository) {
        return args -> {
            // 1. Fix existing users (add passwords, update names to Tunisian)
            List<User> allUsers = userRepository.findAll();
            for (User u : allUsers) {
                boolean changed = false;
                
                // Fix missing passwords
                if (u.getPassword() == null || u.getPassword().isEmpty()) {
                    u.setPassword("password");
                    changed = true;
                }

                // Update default users to Tunisian names and kyba.tn domain
                if ("alice@example.com".equals(u.getEmail()) || "amira@example.com".equals(u.getEmail())) {
                    u.setUsername("Amira Ben Salah");
                    u.setEmail("amira@kyba.tn");
                    changed = true;
                } else if ("bob@example.com".equals(u.getEmail()) || "bilel@example.com".equals(u.getEmail())) {
                    u.setUsername("Bilel Tounsi");
                    u.setEmail("bilel@kyba.tn");
                    changed = true;
                } else if ("charlie@example.com".equals(u.getEmail()) || "chaker@example.com".equals(u.getEmail())) {
                    u.setUsername("Chaker Mejbri");
                    u.setEmail("chaker@kyba.tn");
                    changed = true;
                }

                // Fix generic "User X" names to Tunisian names
                if (u.getUsername().startsWith("User ")) {
                    String[] tunisianNames = {
                        "Mohamed Ali", "Youssef Trabelsi", "Mariem Gharbi", "Ahmed Jlassi", "Fatma Bouazizi",
                        "Karim Saidi", "Hela Dridi", "Walid Ben Amor", "Salma Kallel", "Omar Jaziri"
                    };
                    
                    try {
                        // Extract the number from "User X"
                        int userNum = Integer.parseInt(u.getUsername().replace("User ", "").trim());
                        // Map to a name (using modulo to cycle through names if there are many)
                        int index = (userNum - 1) % tunisianNames.length;
                        
                        String newName = tunisianNames[index];
                        String newEmail = newName.toLowerCase().replace(" ", ".") + "@kyba.tn";
                        
                        u.setUsername(newName);
                        u.setEmail(newEmail);
                        changed = true;
                    } catch (NumberFormatException e) {
                        // Ignore if not a number
                    }
                }

                if (changed) {
                    userRepository.save(u);
                }
            }

            // 2. Create default Tunisian users if they don't exist
            if (userRepository.count() == 0) {
                userRepository.save(new User("Amira Ben Salah", "amira@kyba.tn", "SUPPORT", "password"));
                userRepository.save(new User("Bilel Tounsi", "bilel@kyba.tn", "ADMIN", "password"));
                userRepository.save(new User("Chaker Mejbri", "chaker@kyba.tn", "DEV", "password"));
                
                // Create additional Tunisian users
                String[] extraNames = {
                    "Mohamed Ali", "Youssef Trabelsi", "Mariem Gharbi", "Ahmed Jlassi", "Fatma Bouazizi",
                    "Karim Saidi", "Hela Dridi", "Walid Ben Amor", "Salma Kallel", "Omar Jaziri"
                };
                
                for (int i = 0; i < extraNames.length; i++) {
                    String name = extraNames[i];
                    String email = name.toLowerCase().replace(" ", ".") + "@kyba.tn";
                    String role = (i % 3 == 0) ? "ADMIN" : (i % 2 == 0) ? "SUPPORT" : "DEV";
                    userRepository.save(new User(name, email, role, "password"));
                }
            }
        };
    }
}