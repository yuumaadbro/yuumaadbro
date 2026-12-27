<a href="https://yuumaadbro.github.io/yuumaadbro/">
  <img src="assets/terminal.svg" width="100%" alt="ASCII portrait of Yuma next to a terminal summary: .NET Developer and API Engineer working with C#, JavaScript, TypeScript, ASP.NET Core, Blazor, Angular, SQL Server, MongoDB, Docker, IIS and Azure">
</a>

<p align="center">
  <a href="https://yuumaadbro.github.io/yuumaadbro/"><img src="assets/btn-play.svg" height="36" alt="Open the interactive version"></a>
  <a href="https://www.linkedin.com/in/jes%C3%BAs-blanco-astilleros-116a61271/"><img src="assets/btn-linkedin.svg" height="36" alt="LinkedIn"></a>
</p>

I'm a .NET developer who builds **scalable APIs**, **modern web applications** and **automated backend systems**. I like solutions that are clean, efficient and easy to maintain.

## What I'm building

<a href="https://yuumaadbro.github.io/yuumaadbro/#code">
  <img src="assets/code.svg" width="100%" alt="Bar chart of the code in my public repos, split by language. Most of it is C#.">
</a>

<details>
<summary><b>tfm-iam-attack-lab</b>: three attacks on modern login flows, and the fixes</summary>
<br>

My master's thesis lab. A local Docker Compose setup with a vulnerable API and a secure one side by side, covering token recipient confusion, JWKS spoofing, and missing `state` and `nonce` checks in OAuth 2.0 / OpenID Connect.

`.NET 10` `Keycloak` `Docker Compose` `Python` · [Open the repo](https://github.com/yuumaadbro/tfm-iam-attack-lab)
</details>

<details>
<summary><b>devsecops-m10-jwt-identity-attack</b>: from <code>user</code> to <code>admin</code> by editing a JWT</summary>
<br>

An API that trusts a token without checking its signature, next to one that validates signature, algorithm, issuer, audience and expiry. Includes a token manipulator and tests for both.

`C#` `JWT` `Docker` · [Open the repo](https://github.com/yuumaadbro/devsecops-m10-jwt-identity-attack)
</details>

<details>
<summary><b>CryptoToolsAPI</b>: cryptography as a REST API</summary>
<br>

AES and RSA encryption, hashing, key generation, digital signatures and file encryption, behind JWT authentication and claims-based access control.

`.NET 8` `JWT` `AES` `RSA` · [Open the repo](https://github.com/yuumaadbro/CryptoToolsAPI)
</details>

## My stack

Use the controls on the diagram to zoom and pan.

```mermaid
flowchart LR
  yuma((Yuma)) --> backend[Backend]
  yuma --> frontend[Frontend]
  yuma --> data[Data]
  yuma --> ship[Ship]
  backend --> cs[C#] --> net[.NET 10] --> asp[ASP.NET Core]
  asp --> rest[REST]
  asp --> grpc[gRPC]
  frontend --> ts[TypeScript] --> angular[Angular]
  frontend --> js[JavaScript]
  frontend --> blazor[Blazor]
  data --> sql[(SQL Server)]
  data --> mongo[(MongoDB)]
  ship --> docker[Docker]
  ship --> iis[IIS]
  ship --> azure[Azure]
  classDef hub fill:#d9593f,stroke:#d9593f,color:#12191c
  classDef area fill:#dba062,stroke:#dba062,color:#12191c
  class yuma hub
  class backend,frontend,data,ship area
```

## What I do

| | |
|:--|:--|
| **API development** | RESTful and gRPC APIs with clean architecture and strong testing |
| **Backend engineering** | Services that are scalable, secure and easy to integrate |
| **Deployment and automation** | Full-cycle deployments: hosting, domains and SMTP |
| **AI collaboration** | Training and evaluating AI models for code understanding |

---

📫 **Contact Me**:
- [LinkedIn](https://www.linkedin.com/in/jes%C3%BAs-blanco-astilleros-116a61271/)
- [Email](mailto:jesus.blanco58@protonmail.com)
