# SYSTEM_DESIGN Mode

Use for software, information systems, infrastructure, data platforms, and technical architecture.

## Structure

1. Purpose.
2. Context.
3. Functional requirements.
4. Non-functional requirements.
5. Constraints.
6. Architecture.
7. Components.
8. Interfaces.
9. Data flows.
10. State transitions.
11. Failure handling.
12. Security.
13. Scalability.
14. Observability.
15. Limitations.

## Architecture decision rule

Every major architecture choice should have a reason.

Bad:
> Используется микросервисная архитектура, поскольку она современная.

Better:
> Разделение на сервисы применяется для независимого масштабирования компонентов X и Y, имеющих различный профиль нагрузки.

## Evidence

Where possible, support architecture choices by:
- load profile;
- latency requirement;
- fault-isolation need;
- maintainability constraint;
- deployment model;
- security boundary.
