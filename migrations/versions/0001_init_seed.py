"""init tables and seed data

Revision ID: 0001_init_seed
Revises: 
Create Date: 2025-08-11T17:39:31.876017Z
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_init_seed"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table('items',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('barcode', sa.String(length=64), nullable=False, unique=True),
        sa.Column('title', sa.String(length=256), nullable=False),
        sa.Column('brand', sa.String(length=128)),
        sa.Column('size_label', sa.String(length=64)),
        sa.Column('image', sa.Text()),
        sa.Column('quantity', sa.Integer(), server_default='1', nullable=False),
        sa.Column('department', sa.String(length=64), server_default='שונות', nullable=False),
        sa.Column('purchased', sa.Boolean(), server_default=sa.text('false'), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()'), nullable=False),
    )
    op.create_index('ix_items_barcode', 'items', ['barcode'])

    op.create_table('kits',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('name', sa.String(length=128), nullable=False, unique=True),
    )

    op.create_table('kit_items',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('kit_id', sa.Integer(), sa.ForeignKey('kits.id', ondelete='CASCADE'), nullable=False),
        sa.Column('barcode', sa.String(length=64), nullable=False),
        sa.Column('title', sa.String(length=256), nullable=False),
        sa.Column('quantity', sa.Integer(), server_default='1', nullable=False),
    )
    op.create_index('ix_kit_items_kit_id', 'kit_items', ['kit_id'])

    conn = op.get_bind()
    conn.execute(sa.text("""
        INSERT INTO kits (name) VALUES
        ('מוצרי בסיס: חלב-לחם-ביצים'),
        ('פסטה ורוטב'),
        ('נייר וטואלטיקה');
    """))
    conn.execute(sa.text("""
        INSERT INTO kit_items (kit_id, barcode, title, quantity) VALUES
        (1, '729000001', 'חלב 3%', 1),
        (1, '729000002', 'לחם פרוס', 1),
        (1, '729000003', 'ביצים L 12', 1),
        (2, '729000010', 'פסטה 500ג', 2),
        (2, '729000011', 'רוטב עגבניות 700ג', 1),
        (3, '729000020', 'נייר טואלט 24 גלילים', 1),
        (3, '729000021', 'מגבונים לחים', 1);
    """))
    conn.execute(sa.text("""
        INSERT INTO items (barcode, title, brand, size_label, image, quantity, department, purchased)
        VALUES
        ('729000100', 'חלב 1%', 'תנובה', '1L', NULL, 1, 'חלב וביצים', false),
        ('729000101', 'לחם לבן פרוס', 'אוסם', NULL, NULL, 1, 'מאפיה', false),
        ('729000102', 'קולה 1.5L', 'קוקה קולה', '1.5L', NULL, 2, 'משקאות', false),
        ('729000103', 'פסטה ספגטי 500ג', 'ברילה', '500g', NULL, 1, 'מזווה', false);
    """))

def downgrade():
    op.drop_index('ix_kit_items_kit_id', table_name='kit_items')
    op.drop_table('kit_items')
    op.drop_table('kits')
    op.drop_index('ix_items_barcode', table_name='items')
    op.drop_table('items')
