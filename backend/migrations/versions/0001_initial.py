"""Initial PostgreSQL schema, frozen at revision 0001."""

from alembic import op

revision = "0001"
down_revision = None


def upgrade():
    op.execute(
        """
CREATE TABLE packages (
	name VARCHAR NOT NULL, 
	version VARCHAR NOT NULL, 
	PRIMARY KEY (name)
)
"""
    )
    op.execute(
        """
CREATE TABLE policies (
	work VARCHAR NOT NULL, 
	deadline TIMESTAMP WITH TIME ZONE, 
	penalty FLOAT NOT NULL, 
	PRIMARY KEY (work)
)
"""
    )
    op.execute(
        """
CREATE TABLE settings (
	key VARCHAR NOT NULL, 
	value BOOLEAN NOT NULL, 
	PRIMARY KEY (key)
)
"""
    )
    op.execute(
        """
CREATE TABLE users (
	id SERIAL NOT NULL, 
	name VARCHAR(40) NOT NULL, 
	password VARCHAR NOT NULL, 
	teacher BOOLEAN NOT NULL, 
	active BOOLEAN NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (name)
)
"""
    )
    op.execute(
        """
CREATE TABLE drafts (
	user_id INTEGER NOT NULL, 
	work VARCHAR NOT NULL, 
	files JSON NOT NULL, 
	revision INTEGER NOT NULL, 
	packages JSON NOT NULL, 
	resolved JSON NOT NULL, 
	environment VARCHAR, 
	PRIMARY KEY (user_id, work), 
	FOREIGN KEY(user_id) REFERENCES users (id)
)
"""
    )
    op.execute(
        """
CREATE TABLE jobs (
	id SERIAL NOT NULL, 
	user_id INTEGER NOT NULL, 
	work VARCHAR NOT NULL, 
	action VARCHAR NOT NULL, 
	created TIMESTAMP WITH TIME ZONE NOT NULL, 
	status VARCHAR NOT NULL, 
	snapshot JSON NOT NULL, 
	environment VARCHAR, 
	parameters JSON NOT NULL, 
	penalty FLOAT NOT NULL, 
	result JSON NOT NULL, 
	score FLOAT, 
	PRIMARY KEY (id), 
	FOREIGN KEY(user_id) REFERENCES users (id)
)
"""
    )
    op.execute(
        """
CREATE INDEX ix_jobs_status ON jobs (status)
"""
    )
    op.execute(
        """
CREATE INDEX ix_jobs_user_id ON jobs (user_id)
"""
    )
    op.execute(
        """
CREATE INDEX ix_jobs_work ON jobs (work)
"""
    )
    op.execute(
        """
CREATE TABLE reads (
	user_id INTEGER NOT NULL, 
	week INTEGER NOT NULL, 
	PRIMARY KEY (user_id, week), 
	FOREIGN KEY(user_id) REFERENCES users (id)
)
"""
    )
    op.execute(
        """
CREATE TABLE requests (
	id SERIAL NOT NULL, 
	user_id INTEGER NOT NULL, 
	name VARCHAR NOT NULL, 
	version VARCHAR NOT NULL, 
	status VARCHAR NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(user_id) REFERENCES users (id)
)
"""
    )
    op.execute(
        """
CREATE TABLE sessions (
	token VARCHAR(64) NOT NULL, 
	user_id INTEGER NOT NULL, 
	csrf VARCHAR NOT NULL, 
	expires TIMESTAMP WITH TIME ZONE NOT NULL, 
	PRIMARY KEY (token), 
	FOREIGN KEY(user_id) REFERENCES users (id)
)
"""
    )
    op.execute(
        """
CREATE INDEX ix_sessions_user_id ON sessions (user_id)
"""
    )


def downgrade():
    op.drop_table("sessions")
    op.drop_table("requests")
    op.drop_table("reads")
    op.drop_table("jobs")
    op.drop_table("drafts")
    op.drop_table("users")
    op.drop_table("settings")
    op.drop_table("policies")
    op.drop_table("packages")
