package com.habitlock.studylock.service
import android.content.Intent
import android.os.Bundle
import android.widget.Button
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.MainActivity
import com.habitlock.studylock.R
class LockShieldActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)
        findViewById<Button>(R.id.btnStartStudy)?.setOnClickListener {
            startActivity(Intent(this, MainActivity::class.java)); finish()
        }
    }
    override fun onBackPressed() {
        val h = Intent(Intent.ACTION_MAIN).apply { addCategory(Intent.CATEGORY_HOME); flags = Intent.FLAG_ACTIVITY_NEW_TASK }
        startActivity(h); finish()
    }
}
