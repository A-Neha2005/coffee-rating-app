import sqlite3

def init_db():
    conn = sqlite3.connect('coffee_shop.db')
    cursor = conn.cursor()
    cursor.execute('DROP TABLE IF EXISTS menu')
    cursor.execute('''
        CREATE TABLE menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            votes INTEGER DEFAULT 0,
            image_url TEXT
        )
    ''')
    
    coffees = [
        # New stable image URLs
        ('Ethiopian Yirgacheffe', 'Floral and citrus notes with a light body.', 125, 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?q=80&w=400&auto=format&fit=crop'),
        ('Sumatra Mandheling', 'Earthy, deep, and heavy-bodied flavor.', 151, 'https://images.unsplash.com/photo-1559056199-641a0ac8b55e?q=80&w=400&auto=format&fit=crop'),
        ('Cold Brew Nitro', 'Infused with nitrogen for a creamy, stout-like effect.', 120, 'https://images.unsplash.com/photo-1461023058943-07fcaf1f173d?q=80&w=400&auto=format&fit=crop'),
        ('Vanilla Latte', 'Signature espresso with steamed milk and vanilla syrup.', 125, 'https://images.unsplash.com/photo-1541167760496-1628856ab772?q=80&w=400&auto=format&fit=crop'),
        ('Mexican Chiapas', 'Hints of chocolate, brown sugar, and pear.', 120, 'https://images.unsplash.com/photo-1511920170033-f8396924c348?q=80&w=400&auto=format&fit=crop'),
        ('Cold Brew', 'Steeped for 12 hours for a smooth taste.', 50, 'https://images.unsplash.com/photo-1499961024600-ad094db305cc?q=80&w=400&auto=format&fit=crop'),
        ('Pava Ator', 'A balanced roast with a smooth caramel finish.', 10, 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?q=80&w=400&auto=format&fit=crop')
    ]
    
    cursor.executemany('INSERT INTO menu (name, description, votes, image_url) VALUES (?, ?, ?, ?)', coffees)
    conn.commit()
    conn.close()
    print("Database re-initialized with new image links!")

if __name__ == '__main__':
    init_db()