-- =============================================================================
-- SITM (Students Industrial Training Management System) - MySQL Workbench Schema
-- Target Database: MySQL 8.0+
-- Generated for: Nile University of Nigeria SITM Platform
-- =============================================================================

CREATE DATABASE IF NOT EXISTS `sitm_db` 
    DEFAULT CHARACTER SET utf8mb4 
    DEFAULT COLLATE utf8mb4_unicode_ci;

USE `sitm_db`;

SET FOREIGN_KEY_CHECKS = 0;

-- -----------------------------------------------------------------------------
-- 1. Table: institutions
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `institutions`;
CREATE TABLE `institutions` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `name` VARCHAR(150) NOT NULL,
    `code` VARCHAR(20) NOT NULL,
    `state` VARCHAR(50) NOT NULL,
    `city` VARCHAR(50) NOT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_institutions_code` (`code`),
    UNIQUE KEY `uq_institutions_name` (`name`),
    INDEX `ix_institutions_id` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 2. Table: permissions
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `permissions`;
CREATE TABLE `permissions` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `code` VARCHAR(80) NOT NULL,
    `module` VARCHAR(50) NOT NULL,
    `description` VARCHAR(255) NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_permissions_code` (`code`),
    INDEX `ix_permissions_id` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 3. Table: roles
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `roles`;
CREATE TABLE `roles` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `name` VARCHAR(50) NOT NULL,
    `description` VARCHAR(255) NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_roles_name` (`name`),
    INDEX `ix_roles_id` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 4. Table: skills
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `skills`;
CREATE TABLE `skills` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `name` VARCHAR(80) NOT NULL,
    `category` VARCHAR(50) NOT NULL,
    `description` TEXT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_skills_name` (`name`),
    INDEX `ix_skills_category` (`category`),
    INDEX `ix_skills_id` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 5. Table: users
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `email` VARCHAR(100) NOT NULL,
    `password_hash` VARCHAR(255) NOT NULL,
    `first_name` VARCHAR(50) NOT NULL,
    `last_name` VARCHAR(50) NOT NULL,
    `phone_number` VARCHAR(20) NULL,
    `is_active` TINYINT(1) NOT NULL DEFAULT 1,
    `is_verified` TINYINT(1) NOT NULL DEFAULT 0,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_users_email` (`email`),
    INDEX `ix_users_id` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 6. Table: audit_logs
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `audit_logs`;
CREATE TABLE `audit_logs` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `user_id` INT NULL,
    `action` VARCHAR(50) NOT NULL,
    `entity_name` VARCHAR(50) NOT NULL,
    `entity_id` VARCHAR(50) NULL,
    `old_values` TEXT NULL,
    `new_values` TEXT NULL,
    `ip_address` VARCHAR(45) NULL,
    `user_agent` VARCHAR(255) NULL,
    `timestamp` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    INDEX `ix_audit_logs_user_id` (`user_id`),
    INDEX `ix_audit_logs_action` (`action`),
    INDEX `ix_audit_logs_entity_name` (`entity_name`),
    INDEX `ix_audit_logs_entity_id` (`entity_id`),
    INDEX `ix_audit_logs_timestamp` (`timestamp`),
    INDEX `ix_audit_entity_lookup` (`entity_name`, `entity_id`),
    CONSTRAINT `fk_audit_logs_user_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 7. Table: departments
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `departments`;
CREATE TABLE `departments` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `institution_id` INT NOT NULL,
    `name` VARCHAR(100) NOT NULL,
    `code` VARCHAR(20) NOT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    INDEX `ix_departments_institution_id` (`institution_id`),
    INDEX `ix_departments_id` (`id`),
    CONSTRAINT `fk_departments_institution_id` FOREIGN KEY (`institution_id`) REFERENCES `institutions` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 8. Table: employers
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `employers`;
CREATE TABLE `employers` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `user_id` INT NOT NULL,
    `company_name` VARCHAR(150) NOT NULL,
    `rc_number` VARCHAR(50) NULL,
    `industry_sector` VARCHAR(80) NOT NULL,
    `address` VARCHAR(255) NOT NULL,
    `city` VARCHAR(50) NOT NULL,
    `state` VARCHAR(50) NOT NULL,
    `latitude` DECIMAL(10, 7) NOT NULL,
    `longitude` DECIMAL(10, 7) NOT NULL,
    `website` VARCHAR(150) NULL,
    `contact_phone` VARCHAR(25) NOT NULL,
    `verification_status` VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    `verified_at` DATETIME NULL,
    `verified_by_user_id` INT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_employers_user_id` (`user_id`),
    UNIQUE KEY `uq_employers_rc_number` (`rc_number`),
    INDEX `ix_employers_company_name` (`company_name`),
    INDEX `ix_employers_industry_sector` (`industry_sector`),
    INDEX `ix_employers_verification_status` (`verification_status`),
    INDEX `ix_employers_id` (`id`),
    CONSTRAINT `fk_employers_user_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_employers_verified_by` FOREIGN KEY (`verified_by_user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 9. Table: notifications
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `notifications`;
CREATE TABLE `notifications` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `user_id` INT NOT NULL,
    `title` VARCHAR(100) NOT NULL,
    `message` TEXT NOT NULL,
    `notification_type` VARCHAR(30) NOT NULL,
    `is_read` TINYINT(1) NOT NULL DEFAULT 0,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    INDEX `ix_notifications_user_id` (`user_id`),
    INDEX `ix_notifications_notification_type` (`notification_type`),
    INDEX `ix_notifications_is_read` (`is_read`),
    INDEX `ix_notifications_created_at` (`created_at`),
    INDEX `ix_notifications_id` (`id`),
    CONSTRAINT `fk_notifications_user_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 10. Table: role_permissions
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `role_permissions`;
CREATE TABLE `role_permissions` (
    `role_id` INT NOT NULL,
    `permission_id` INT NOT NULL,
    `assigned_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`role_id`, `permission_id`),
    CONSTRAINT `fk_role_permissions_role_id` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_role_permissions_perm_id` FOREIGN KEY (`permission_id`) REFERENCES `permissions` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 11. Table: user_roles
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `user_roles`;
CREATE TABLE `user_roles` (
    `user_id` INT NOT NULL,
    `role_id` INT NOT NULL,
    `assigned_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`user_id`, `role_id`),
    CONSTRAINT `fk_user_roles_user_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_user_roles_role_id` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 12. Table: user_sessions
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `user_sessions`;
CREATE TABLE `user_sessions` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `user_id` INT NOT NULL,
    `refresh_token_hash` VARCHAR(255) NOT NULL,
    `ip_address` VARCHAR(45) NULL,
    `user_agent` VARCHAR(255) NULL,
    `expires_at` DATETIME NOT NULL,
    `is_revoked` TINYINT(1) NOT NULL DEFAULT 0,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_user_sessions_token_hash` (`refresh_token_hash`),
    INDEX `ix_user_sessions_user_id` (`user_id`),
    INDEX `ix_user_sessions_id` (`id`),
    CONSTRAINT `fk_user_sessions_user_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 13. Table: opportunities
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `opportunities`;
CREATE TABLE `opportunities` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `employer_id` INT NOT NULL,
    `title` VARCHAR(120) NOT NULL,
    `description` TEXT NOT NULL,
    `department_focus` VARCHAR(80) NULL,
    `slots_available` INT NOT NULL DEFAULT 1,
    `stipend_amount` DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    `currency` VARCHAR(5) NOT NULL DEFAULT 'NGN',
    `work_mode` VARCHAR(20) NOT NULL,
    `address` VARCHAR(255) NOT NULL,
    `city` VARCHAR(50) NOT NULL,
    `state` VARCHAR(50) NOT NULL,
    `latitude` DECIMAL(10, 7) NOT NULL,
    `longitude` DECIMAL(10, 7) NOT NULL,
    `duration_weeks` INT NOT NULL,
    `application_deadline` DATE NOT NULL,
    `status` VARCHAR(25) NOT NULL DEFAULT 'OPEN',
    `approved_by_user_id` INT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    INDEX `ix_opportunities_employer_id` (`employer_id`),
    INDEX `ix_opportunities_title` (`title`),
    INDEX `ix_opportunities_status` (`status`),
    INDEX `ix_opportunities_id` (`id`),
    CONSTRAINT `fk_opportunities_employer_id` FOREIGN KEY (`employer_id`) REFERENCES `employers` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_opportunities_approved_by` FOREIGN KEY (`approved_by_user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 14. Table: students
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `students`;
CREATE TABLE `students` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `user_id` INT NOT NULL,
    `matric_number` VARCHAR(30) NOT NULL,
    `institution_id` INT NOT NULL,
    `department_id` INT NOT NULL,
    `current_level` INT NOT NULL,
    `cgpa` DECIMAL(3, 2) NULL,
    `preferred_location` VARCHAR(100) NULL,
    `latitude` DECIMAL(10, 7) NULL,
    `longitude` DECIMAL(10, 7) NULL,
    `cv_file_url` VARCHAR(255) NULL,
    `availability_start` DATE NOT NULL,
    `availability_end` DATE NOT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_students_user_id` (`user_id`),
    UNIQUE KEY `uq_students_matric_number` (`matric_number`),
    INDEX `ix_students_institution_id` (`institution_id`),
    INDEX `ix_students_department_id` (`department_id`),
    INDEX `ix_students_id` (`id`),
    CONSTRAINT `fk_students_user_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_students_institution_id` FOREIGN KEY (`institution_id`) REFERENCES `institutions` (`id`) ON DELETE RESTRICT,
    CONSTRAINT `fk_students_department_id` FOREIGN KEY (`department_id`) REFERENCES `departments` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 15. Table: applications
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `applications`;
CREATE TABLE `applications` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `student_id` INT NOT NULL,
    `opportunity_id` INT NOT NULL,
    `status` VARCHAR(30) NOT NULL DEFAULT 'APPLIED',
    `applied_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `response_deadline` DATETIME NULL,
    `responded_at` DATETIME NULL,
    `employer_notes` TEXT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_student_opportunity_application` (`student_id`, `opportunity_id`),
    INDEX `ix_applications_student_id` (`student_id`),
    INDEX `ix_applications_opportunity_id` (`opportunity_id`),
    INDEX `ix_applications_status` (`status`),
    INDEX `ix_applications_id` (`id`),
    CONSTRAINT `fk_applications_student_id` FOREIGN KEY (`student_id`) REFERENCES `students` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_applications_opportunity_id` FOREIGN KEY (`opportunity_id`) REFERENCES `opportunities` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 16. Table: match_recommendations
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `match_recommendations`;
CREATE TABLE `match_recommendations` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `student_id` INT NOT NULL,
    `opportunity_id` INT NOT NULL,
    `total_match_score` DECIMAL(5, 2) NOT NULL,
    `skill_score` DECIMAL(5, 2) NOT NULL,
    `location_score` DECIMAL(5, 2) NOT NULL,
    `distance_km` DECIMAL(8, 2) NOT NULL,
    `skill_gap_details` TEXT NOT NULL,
    `explanation_text` TEXT NOT NULL,
    `computed_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_student_opportunity_match` (`student_id`, `opportunity_id`),
    INDEX `ix_match_recommendations_student_id` (`student_id`),
    INDEX `ix_match_recommendations_opportunity_id` (`opportunity_id`),
    INDEX `ix_match_recommendations_computed_at` (`computed_at`),
    INDEX `ix_match_recommendations_id` (`id`),
    CONSTRAINT `fk_match_student_id` FOREIGN KEY (`student_id`) REFERENCES `students` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_match_opportunity_id` FOREIGN KEY (`opportunity_id`) REFERENCES `opportunities` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 17. Table: opportunity_skills
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `opportunity_skills`;
CREATE TABLE `opportunity_skills` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `opportunity_id` INT NOT NULL,
    `skill_id` INT NOT NULL,
    `importance_level` VARCHAR(20) NOT NULL,
    `weight` DECIMAL(3, 2) NOT NULL,
    `min_proficiency` VARCHAR(20) NOT NULL,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_opportunity_skill` (`opportunity_id`, `skill_id`),
    INDEX `ix_opportunity_skills_opportunity_id` (`opportunity_id`),
    INDEX `ix_opportunity_skills_skill_id` (`skill_id`),
    INDEX `ix_opportunity_skills_id` (`id`),
    CONSTRAINT `fk_opp_skills_opp_id` FOREIGN KEY (`opportunity_id`) REFERENCES `opportunities` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_opp_skills_skill_id` FOREIGN KEY (`skill_id`) REFERENCES `skills` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 18. Table: student_skills
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `student_skills`;
CREATE TABLE `student_skills` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `student_id` INT NOT NULL,
    `skill_id` INT NOT NULL,
    `proficiency_level` VARCHAR(20) NOT NULL,
    `years_experience` DECIMAL(3, 1) NOT NULL,
    `verified_by_coordinator` TINYINT(1) NOT NULL DEFAULT 0,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_student_skill` (`student_id`, `skill_id`),
    INDEX `ix_student_skills_student_id` (`student_id`),
    INDEX `ix_student_skills_skill_id` (`skill_id`),
    INDEX `ix_student_skills_id` (`id`),
    CONSTRAINT `fk_stud_skills_student_id` FOREIGN KEY (`student_id`) REFERENCES `students` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_stud_skills_skill_id` FOREIGN KEY (`skill_id`) REFERENCES `skills` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 19. Table: placements
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `placements`;
CREATE TABLE `placements` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `application_id` INT NOT NULL,
    `student_id` INT NOT NULL,
    `employer_id` INT NOT NULL,
    `coordinator_id` INT NOT NULL,
    `academic_supervisor_id` INT NULL,
    `industry_supervisor_id` INT NULL,
    `start_date` DATE NOT NULL,
    `end_date` DATE NOT NULL,
    `coordinator_approval_status` VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    `coordinator_approved_at` DATETIME NULL,
    `coordinator_remarks` TEXT NULL,
    `placement_status` VARCHAR(20) NOT NULL DEFAULT 'SCHEDULED',
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uq_placements_application_id` (`application_id`),
    INDEX `ix_placements_student_id` (`student_id`),
    INDEX `ix_placements_employer_id` (`employer_id`),
    INDEX `ix_placements_coordinator_id` (`coordinator_id`),
    INDEX `ix_placements_academic_supervisor_id` (`academic_supervisor_id`),
    INDEX `ix_placements_industry_supervisor_id` (`industry_supervisor_id`),
    INDEX `ix_placements_coordinator_approval_status` (`coordinator_approval_status`),
    INDEX `ix_placements_placement_status` (`placement_status`),
    INDEX `ix_placements_id` (`id`),
    CONSTRAINT `fk_placements_application_id` FOREIGN KEY (`application_id`) REFERENCES `applications` (`id`) ON DELETE RESTRICT,
    CONSTRAINT `fk_placements_student_id` FOREIGN KEY (`student_id`) REFERENCES `students` (`id`) ON DELETE RESTRICT,
    CONSTRAINT `fk_placements_employer_id` FOREIGN KEY (`employer_id`) REFERENCES `employers` (`id`) ON DELETE RESTRICT,
    CONSTRAINT `fk_placements_coordinator_id` FOREIGN KEY (`coordinator_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
    CONSTRAINT `fk_placements_academic_sup_id` FOREIGN KEY (`academic_supervisor_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
    CONSTRAINT `fk_placements_industry_sup_id` FOREIGN KEY (`industry_supervisor_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 20. Table: logbook_entries
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `logbook_entries`;
CREATE TABLE `logbook_entries` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `placement_id` INT NOT NULL,
    `week_number` INT NOT NULL,
    `entry_date` DATE NOT NULL,
    `tasks_performed` TEXT NOT NULL,
    `skills_applied` TEXT NOT NULL,
    `hours_worked` DECIMAL(4, 1) NOT NULL,
    `industry_supervisor_status` VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    `industry_supervisor_feedback` TEXT NULL,
    `academic_supervisor_status` VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    `academic_supervisor_comment` TEXT NULL,
    `submitted_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `approved_at` DATETIME NULL,
    PRIMARY KEY (`id`),
    INDEX `ix_logbook_entries_placement_id` (`placement_id`),
    INDEX `ix_logbook_entries_id` (`id`),
    CONSTRAINT `fk_logbook_entries_placement_id` FOREIGN KEY (`placement_id`) REFERENCES `placements` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------------------------
-- 21. Table: supervision_evaluations
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS `supervision_evaluations`;
CREATE TABLE `supervision_evaluations` (
    `id` INT AUTO_INCREMENT NOT NULL,
    `placement_id` INT NOT NULL,
    `supervisor_id` INT NOT NULL,
    `visit_type` VARCHAR(20) NOT NULL,
    `visit_date` DATE NOT NULL,
    `technical_score` INT NOT NULL,
    `attendance_discipline_score` INT NOT NULL,
    `supervisor_remarks` TEXT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (`id`),
    INDEX `ix_supervision_evaluations_placement_id` (`placement_id`),
    INDEX `ix_supervision_evaluations_supervisor_id` (`supervisor_id`),
    INDEX `ix_supervision_evaluations_id` (`id`),
    CONSTRAINT `fk_supervision_placement_id` FOREIGN KEY (`placement_id`) REFERENCES `placements` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_supervision_supervisor_id` FOREIGN KEY (`supervisor_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

SET FOREIGN_KEY_CHECKS = 1;
