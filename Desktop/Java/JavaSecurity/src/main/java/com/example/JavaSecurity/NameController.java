package com.example.JavaSecurity;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.Optional;

@RestController
@RequestMapping("/api")
public class NameController {

    @Autowired
    private NameRepository nameRepository;

    @PostMapping("/name")
    public String createName(@RequestBody String name) {
        NameEntity nameEntity = new NameEntity();
        nameEntity.setName(name);
        nameRepository.save(nameEntity);
        return "Name created successfully with ID: " + nameEntity.getId();
    }

    @GetMapping("/name/{id}")
    public String getName(@PathVariable Long id) {
        Optional<NameEntity> nameEntity = nameRepository.findById(id);
        return nameEntity.map(entity -> "Name found: " + entity.getName())
                .orElseThrow(() -> new UserNotFoundException("User not found with id: " + id));
    }

    @PutMapping("/name/{id}")
    public NameEntity updateName(@PathVariable Long id, @RequestBody NameEntity updatedName) {
        return nameRepository.findById(id).map(name -> {
            name.setName(updatedName.getName());
            return nameRepository.save(name);
        }).orElseThrow(() -> new UserNotFoundException("User not found with id: " + id));
    }

    @PatchMapping("/name/{id}")
    public NameEntity partiallyUpdateName(@PathVariable Long id, @RequestBody String newName) {
        return nameRepository.findById(id).map(name -> {
            name.setName(newName);
            return nameRepository.save(name);
        }).orElseThrow(() -> new UserNotFoundException("User not found with id: " + id));
    }
}
