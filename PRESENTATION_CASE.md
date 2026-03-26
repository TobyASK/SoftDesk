# Mon cas pratique Postman (pret pour ma soutenance)

Je lance d'abord le serveur:
- `python manage.py runserver`

## Mes valeurs de demo
- Owner username: `owner_demo_oc`
- Owner email: `owner_demo_oc@example.com`
- Contributor username: `contrib_demo_oc`
- Contributor email: `contrib_demo_oc@example.com`
- Mot de passe (pour les 2 users): `securepass123`
- Nom du projet: `Toto App test`

Si `Register` retourne `400` (username deja pris), je change username/email
avec un suffixe (ex: `owner_demo_oc_2`, `contrib_demo_oc_2`) et je reutilise
ces memes valeurs dans les requetes token.

## Mes variables Postman a remplir
- `owner_access_token`
- `contrib_access_token`
- `project_id`
- `issue_id`
- `comment_id`
- `contrib_user_id`

## Mon deroule de demo (pas a pas)

### 1) Je cree le owner
Nom de la requete:
- `Register User`
Chemin Postman:
- `SoftDesk API > Authentication > Register User`

Requete:
- `POST /api/v1/auth/register/`
Body:

```json
{
	"username": "owner_demo_oc",
	"email": "owner_demo_oc@example.com",
	"first_name": "Owner",
	"last_name": "Demo",
	"age": 25,
	"password": "securepass123",
	"password_confirm": "securepass123",
	"can_be_contacted": true,
	"can_data_be_shared": false
}
```

Ce que je dois voir:
- Status `201`
- Presence de `id` et `username = owner_demo_oc`

### 2) Je cree le contributor
Nom de la requete:
- `Register User` (reutilisee)
Chemin Postman:
- `SoftDesk API > Authentication > Register User`

Requete:
- `POST /api/v1/auth/register/`
Body:

```json
{
	"username": "contrib_demo_oc",
	"email": "contrib_demo_oc@example.com",
	"first_name": "Contrib",
	"last_name": "Demo",
	"age": 26,
	"password": "securepass123",
	"password_confirm": "securepass123",
	"can_be_contacted": true,
	"can_data_be_shared": false
}
```

Ce que je dois voir:
- Status `201`
- Presence de `id` et `username = contrib_demo_oc`

### 3) Je recupere le token du owner
Nom de la requete:
- `Obtain Token`
Chemin Postman:
- `SoftDesk API > Authentication > Obtain Token`

Requete:
- `POST /api/v1/auth/token/`
Body:

```json
{
	"username": "owner_demo_oc",
	"password": "securepass123"
}
```

Ce que je dois voir:
- Status `200`
- `access` et `refresh` presentes

Ce que je fais:
- Je copie `access` dans `owner_access_token`

### 4) Je recupere le token du contributor
Nom de la requete:
- `Obtain Token` (reutilisee)
Chemin Postman:
- `SoftDesk API > Authentication > Obtain Token`

Requete:
- `POST /api/v1/auth/token/`
Body:

```json
{
	"username": "contrib_demo_oc",
	"password": "securepass123"
}
```

Ce que je dois voir:
- Status `200`
- `access` et `refresh` presentes

Ce que je fais:
- Je copie `access` dans `contrib_access_token`

### 5) Je recupere l'id du contributor
Nom de la requete:
- `List All Users`
Chemin Postman:
- `SoftDesk API > Authentication > List All Users`

Requete:
- `GET /api/v1/auth/users/?page=1&page_size=100`
Headers:
- `Authorization: Bearer {{owner_access_token}}`

Ce que je dois voir:
- Status `200`
- `results` contient `contrib_demo_oc`

Ce que je fais:
- Je copie l'`id` de `contrib_demo_oc` dans `contrib_user_id`

### 6) Je cree le projet
Nom de la requete:
- `Create Project`
Chemin Postman:
- `SoftDesk API > Projects > Create Project`

Requete:
- `POST /api/v1/projects/`
Headers:
- `Authorization: Bearer {{owner_access_token}}`
Body:

```json
{
	"name": "Toto App test",
	"description": "A responsive web application",
	"type": "front-end"
}
```

Ce que je dois voir:
- Status `201`
- Reponse contient `id`, `name = Toto App test`

Ce que je fais:
- Je copie `id` dans `project_id`

### 7) J'ajoute le contributor au projet
Nom de la requete:
- `Add Contributor`
Chemin Postman:
- `SoftDesk API > Projects > Add Contributor`

Requete:
- `POST /api/v1/projects/{{project_id}}/contributor/`
Headers:
- `Authorization: Bearer {{owner_access_token}}`
Body:

```json
{
	"user_id": {{contrib_user_id}}
}
```

Ce que je dois voir:
- Status `201`
- Reponse contient au minimum `id`, `user` et `role`

### 8) Je cree une issue
Nom de la requete:
- `Create Issue`
Chemin Postman:
- `SoftDesk API > Issues > Create Issue`

Requete:
- `POST /api/v1/projects/{{project_id}}/issues/`
Headers:
- `Authorization: Bearer {{owner_access_token}}`
Body:

```json
{
	"title": "Bug responsive",
	"description": "Le layout casse sur mobile",
	"priority": "HIGH",
	"tag": "BUG",
	"status": "To Do",
	"assignee_id": {{contrib_user_id}}
}
```

Ce que je dois voir:
- Status `201`
- Reponse contient `id` de l'issue

Ce que je fais:
- Je copie `id` dans `issue_id`

### 9) Je cree un commentaire (owner)
Nom de la requete:
- `Create Comment`
Chemin Postman:
- `SoftDesk API > Comments > Create Comment`

Requete:
- `POST /api/v1/projects/{{project_id}}/issues/{{issue_id}}/comments/`
Headers:
- `Authorization: Bearer {{owner_access_token}}`
Body:

```json
{
	"description": "Commentaire owner"
}
```

Ce que je dois voir:
- Status `201`
- Reponse contient `id` du commentaire

Ce que je fais:
- Je copie `id` dans `comment_id`

### 10) Je teste la permission (non-auteur)
Nom de la requete:
- `Update Comment`
Chemin Postman:
- `SoftDesk API > Comments > Update Comment`

Requete:
- `PATCH /api/v1/projects/{{project_id}}/issues/{{issue_id}}/comments/{{comment_id}}/`
Headers:
- `Authorization: Bearer {{contrib_access_token}}`
Body:

```json
{
	"description": "Tentative non autorisee"
}
```

Ce que je dois voir:
- Status `403`
- Message d'erreur de permission

### 11) Je fais le cleanup
Nom des requetes:
- `Delete Comment`
- `Delete Issue`
- `Delete Project`
Chemins Postman:
- `SoftDesk API > Comments > Delete Comment`
- `SoftDesk API > Issues > Delete Issue`
- `SoftDesk API > Projects > Delete Project`

Requetes:
- `DELETE /api/v1/projects/{{project_id}}/issues/{{issue_id}}/comments/{{comment_id}}/`
- `DELETE /api/v1/projects/{{project_id}}/issues/{{issue_id}}/`
- `DELETE /api/v1/projects/{{project_id}}/`

Headers:
- `Authorization: Bearer {{owner_access_token}}`

Ce que je dois voir:
- Status `204` sur chaque suppression